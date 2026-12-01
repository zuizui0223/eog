"""One public Europe PMC request, archive manifest only, no response parsing."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import stat
from urllib.request import Request, HTTPRedirectHandler, build_opener
import zipfile

URL = 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13663515/supplementaryFiles'
MEMBER = 'animals-16-03014-s001.zip'
CAP = 67108864
EXPANDED = 268435456
ENTRIES = 1000

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def safe_manifest(z):
    infos = z.infolist()
    if len(infos) > ENTRIES or sum(i.file_size for i in infos) > EXPANDED:
        raise ValueError('archive resource cap exceeded')
    names = set()
    for i in infos:
        p = PurePosixPath(i.filename)
        k = i.filename.casefold()
        if (not i.filename or p.is_absolute() or '..' in p.parts or '\\' in i.filename
                or k in names or stat.S_ISLNK(i.external_attr >> 16) or i.flag_bits & 1):
            raise ValueError('unsafe archive member')
        names.add(k)
    if z.testzip() is not None:
        raise ValueError('CRC failure')
    return [{'name': i.filename, 'bytes': i.file_size, 'crc32': f'{i.CRC:08x}'}
            for i in infos if not i.is_dir()]


def inspect(raw):
    if len(raw) > CAP:
        raise ValueError('compressed size limit')
    r = {'outer_bytes': len(raw), 'outer_sha256': hashlib.sha256(raw).hexdigest(),
         'publisher_checksum_verified': False, 'response_rows_parsed': 0,
         'response_access_authorized': False}
    with zipfile.ZipFile(io.BytesIO(raw)) as outer:
        r['outer_manifest'] = safe_manifest(outer)
        targets = [i for i in outer.infolist() if not i.is_dir() and PurePosixPath(i.filename).name == MEMBER]
        if len(targets) != 1:
            r['status'] = 'HOLD_PUBLISHER_MEMBER_IDENTITY'
            return r
        if targets[0].file_size > CAP:
            raise ValueError('nested archive size limit')
        nested = outer.read(targets[0])
    with zipfile.ZipFile(io.BytesIO(nested)) as z:
        r.update(inner_sha256=hashlib.sha256(nested).hexdigest(), inner_bytes=len(nested),
                 inner_manifest=safe_manifest(z), status='MANIFEST_ONLY_SCHEMA_PENDING')
    return r


def self_test():
    a = io.BytesIO()
    with zipfile.ZipFile(a, 'w') as z:
        z.writestr('Dataset S1.csv', b'time,tide,fish\n2000-01-01,2,SECRET_FIXTURE\n')
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        z.writestr(MEMBER, a.getvalue())
    r = inspect(b.getvalue())
    assert r['status'] == 'MANIFEST_ONLY_SCHEMA_PENDING' and r['response_rows_parsed'] == 0
    assert 'SECRET_FIXTURE' not in json.dumps(r)
    assert r['inner_manifest'][0]['name'] == 'Dataset S1.csv'
    bad = io.BytesIO()
    with zipfile.ZipFile(bad, 'w') as z:
        z.writestr('../bad.csv', b'')
    try:
        inspect(bad.getvalue())
    except ValueError:
        pass
    else:
        raise AssertionError('unsafe archive accepted')
    assert inspect(a.getvalue())['status'] == 'HOLD_PUBLISHER_MEMBER_IDENTITY'
    print('Offline archive-manifest fixtures passed.')


def fetch():
    p = json.loads(Path(__file__).with_name('caoe_supplement_intake_protocol.json').read_text())
    if (p['status'] != 'FROZEN_BEFORE_ARCHIVE_FETCH' or p['url'] != URL or p['expected_member'] != MEMBER
        or p['max_ci_attempts'] != 1 or p['timeout_seconds'] != 25 or p['compressed_limit_bytes'] != CAP
        or p['uncompressed_limit_bytes'] != EXPANDED or p['max_entries'] != ENTRIES or p['redirects'] is not False):
        raise ValueError('frozen contract mismatch')
    r = {'url': URL, 'requests': 1, 'response_rows_parsed': 0, 'response_access_authorized': False, 'scores': 0}
    try:
        req = Request(URL, headers={'Accept':'application/zip', 'User-Agent':'EOG-public-supplement-audit/1.0'})
        with build_opener(NoRedirect()).open(req, timeout=25) as resp:
            r['http_status'] = resp.status
            if resp.geturl() != URL:
                raise ValueError('unexpected endpoint')
            raw = resp.read(CAP+1)
        r.update(inspect(raw))
    except Exception as e:
        r.update(status='HOLD_REQUEST_OR_ARCHIVE', error_type=type(e).__name__,
                 http_error_code=getattr(e, 'code', None))
    return r

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--self-test', action='store_true')
    p.add_argument('--input', type=Path)
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    if a.self_test:
        self_test()
    elif a.output:
        r = inspect(a.input.read_bytes()) if a.input else fetch()
        a.output.write_text(json.dumps(r, indent=2)+'\n')
        print(r['status'])
    else:
        p.error('--output required')
