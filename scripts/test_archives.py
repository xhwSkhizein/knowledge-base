import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import archives


class ArchiveTests(unittest.TestCase):
    def test_all_existing_sources_and_checksums(self):
        records = json.loads(archives.MANIFEST.read_text())
        result = archives.read_manifest([r['url'] for r in records])
        self.assertTrue(any(r['kind']=='pdf' for r in result.values() if r['status']=='archived'))
        self.assertTrue(any(r['kind']=='markdown' for r in result.values() if r['status']=='archived'))
        with self.assertRaises(ValueError):
            archives.read_manifest([*result,'https://example.org/missing'])

    def test_tamper_is_rejected(self):
        records = json.loads(archives.MANIFEST.read_text())
        original = next(r for r in records if r['status']=='archived')
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / original['id']
            target.mkdir()
            (target / original['archive_file']).write_bytes(b'not the original')
            manifest = Path(tmp)/'manifest.json'
            manifest.write_text(json.dumps([original]))
            with patch.object(archives,'SOURCES',Path(tmp)),patch.object(archives,'MANIFEST',manifest):
                with self.assertRaisesRegex(ValueError,'Changed original'):
                    archives.read_manifest([original['url']])

    def test_reading_copy_is_not_active_html_or_remote_images(self):
        value=archives.reading_copy('<script>evil()</script>\n![alt](./pic.png)\n[doc](./doc.md)\n```sh\necho hello\n```','https://github.com/a/b/blob/rev/README.md')
        self.assertNotIn('<script>',value)
        self.assertNotIn('![alt]',value)
        self.assertIn('https://github.com/a/b/blob/rev/doc.md',value)
        self.assertIn('```sh\necho hello\n```',value)

if __name__ == '__main__':
    unittest.main()
