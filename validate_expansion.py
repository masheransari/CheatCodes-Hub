"""Validate the content patch and its research cross-references."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))

def unique(items):
    items = list(items)
    assert len(items) == len(set(items)), items
    return set(items)

def route_key(gid, cid, route):
    return (gid, cid, route['method'], route['value'], tuple(route['platformIds']))

manifest, catalog = map(load, ('manifest.json', 'catalog.json'))
assert manifest['dataVersion'] == catalog['dataVersion']
assert manifest['schemaVersion'] == catalog['schemaVersion'] == 1
assert unique(g['id'] for g in catalog['games']) == set(manifest['gameFiles'])
assert set(manifest['files']) == {'catalog.json', 'sources.json', *manifest['gameFiles'].values()}
for path, expected in manifest['files'].items():
    raw = (ROOT / path).read_bytes()
    assert expected['bytes'] == len(raw), path
    assert expected['sha256'] == hashlib.sha256(raw).hexdigest(), path
sources = unique(s['id'] for s in load('sources.json')['sources'])
report = load('coverage-report.json')
register = load('evidence-register.json')
published = {}
input_keys = set()
assignments = 0
method_counts = Counter()
for game in catalog['games']:
    gid = game['id']
    assert game['dataFile'] == manifest['gameFiles'][gid]
    metadata_platforms = unique(game['supportedPlatformIds'])
    metadata_editions = unique(game['editionIds'])
    for key in ('localIconAsset','localCoverAsset'):
        assert (ROOT / game[key]).is_file(), game[key]
    data = load(game['dataFile'])
    assert data['gameId'] == gid and data['schemaVersion'] == 1
    published[gid] = unique(c['id'] for c in data['cheats'])
    assert len(published[gid]) == game['displayCheatCount'] == report['gameCounts'][gid]
    scoped_inputs = {}
    for cheat in data['cheats']:
        assert not cheat['onlineOnly'] and cheat['inputs']
        assert cheat['verification']['sourceIds'] and set(cheat['verification']['sourceIds']) <= sources
        methods = {'typed_code','phone_number','button_sequence','phrase','command'}
        for inp in cheat['inputs']:
            assert inp['value'].strip() and inp['method'] in methods
            method_counts[inp['method']] += 1
            assert inp['platformIds'] and unique(inp['platformIds']) <= metadata_platforms
            assert inp['editionIds'] and unique(inp['editionIds']) <= metadata_editions
            assert (k := route_key(gid, cheat['id'], inp)) not in input_keys, k
            input_keys.add(k)
            assignments += len(inp['platformIds'])
            if inp['method'] == 'phone_number':
                assert re.fullmatch(r'#?\d+(?:-\d+)*', inp['value']), inp
            if inp['method'] == 'button_sequence':
                assert re.fullmatch(r'[A-Z0-9]+(?:, [A-Z0-9]+)+', inp['value']), inp
            for platform in inp['platformIds']:
                for edition in inp['editionIds']:
                    scoped = (platform, edition, inp['method'], inp['value'].casefold())
                    assert scoped not in scoped_inputs, (gid, scoped, cheat['id'])
                    scoped_inputs[scoped] = cheat['id']
assert len(input_keys) == report['totalInputRecords']
assert assignments == report['totalPlatformAssignments']
assert dict(method_counts) == report['inputMethodCounts']
assert input_keys == unique(route_key(e['gameId'], e['cheatId'], e['input']) for e in register['inputEvidence'])
for name in ['inputEvidence','templateEvidence','stagedEvidence']:
    for e in register[name]:
        assert e['sourceIds'] and set(e['sourceIds']) <= sources
templates = load('command-templates.json')['templates']
staged = load('staged-inputs.json')['entries']
assert templates == register['templateEvidence'] and staged == register['stagedEvidence']
assert len(unique(t['id'] for t in templates)) == report['commandTemplates']
assert len(unique(t['id'] for t in staged)) == report['stagedInputs']
for template in templates:
    assert template['gameId'] in published and template['copyAsExecutable'] is False
vi = load('gta-vi-reports.json')
assert len(published['gta-vi']) == report['activeGtaVI'] == report['reportedGtaVI'] == 61
assert unique(c['id'] for c in vi['cheats']) == published['gta-vi']
assert set(vi['releaseSourceIds']) <= sources
for c in vi['cheats']:
    assert c['verification']['status'] == 'unverified'
    assert c['guideAudit']['deviceTested'] is False
    assert set(c['verification']['sourceIds']) <= sources
assert not {register['gtaVIReportPath'], 'staged-inputs.json','command-templates.json'} & set(manifest['files'])
print(f"PASS: {len(published)} game files, {sum(map(len, published.values()))} effects, {len(input_keys)} input records, {assignments} platform assignments.")
print(f"PASS: {len(sources)} source IDs, exact evidence-route coverage, {len(templates)} templates, {len(staged)} staged entries, and {len(vi['cheats'])} active GTA VI records with separate audit archive.")
print('PASS: All manifest byte counts and SHA-256 hashes, catalog relationships, edition IDs, asset paths, and duplicate scoped inputs.')
print('Scope: structural and provenance validation. No Android app or game-device testing ran.')
