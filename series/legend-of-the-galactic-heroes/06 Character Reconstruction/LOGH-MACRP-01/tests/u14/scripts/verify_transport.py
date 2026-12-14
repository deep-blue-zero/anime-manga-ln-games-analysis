"""Verify original submission bytes and the readable response exports.

The original mixed or Windows endings are escaped inside JSON. Git sees LF
text. No submission must be reconstructed by guessing its newline convention.
"""
from records import TEST, load, rows, sha, unique
import json


def check(test=TEST):
    rd = test / 'receipts'
    originals = unique((r['id'], r) for r in rows(rd / 'submissions.jsonl'))
    exports = unique((r['id'], r) for r in rows(rd / 'respondents.jsonl'))
    escrow = unique((r['id'], r['utf8'].encode()) for r in rows(rd / 'crlf.jsonl'))
    assert originals.keys() == exports.keys() == load(test / 'ADMINISTRATION.json')['batches'].keys()
    assert len(escrow) == 32 and escrow.keys() <= originals.keys()
    assert set(originals) == {p.stem for p in (test / 'responses').glob('*.json')}
    for tag, original in originals.items():
        exported = exports[tag]
        view = test / 'responses' / (tag + '.json')
        data = view.read_bytes()
        submission = escrow.get(tag, data)
        assert (b'\r' in submission) == (tag in escrow)
        assert b'\r' not in data and data == submission.replace(b'\r\n', b'\n')
        assert original['sha256'] == sha(submission) and original['bytes'] == len(submission)
        assert exported == dict(original, sha256=sha(data), bytes=len(data),
                                submitted_sha256=sha(submission), submitted_bytes=len(submission))
        assert load(view) == json.loads(submission.decode('utf-8-sig'), object_pairs_hook=unique)
    print('Verified', len(originals), 'original response digests and exports, including',
          len(escrow), 'verbatim submissions preserved with escaped carriage returns.')


if __name__ == '__main__':
    check()
