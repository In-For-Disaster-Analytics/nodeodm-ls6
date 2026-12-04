import math
import os
import tempfile
import unittest

from opendm.gcp import GCPFile


class TestGCPUtmCopy(unittest.TestCase):
    def convert(self, rows):
        folder = tempfile.mkdtemp()
        source = os.path.join(folder, 'gcp_list.txt')
        with open(source, 'w') as f:
            f.write('EPSG:4326\n' + '\n'.join(rows) + '\n')
        output = GCPFile(source).create_utm_copy(os.path.join(folder, 'utm.txt'), filenames=['a.JPG', 'b.JPG'])
        return GCPFile(output)

    def test_missing_height_stays_horizontal_only(self):
        utm = self.convert(['-97.72493114 30.39043935 nan 2693.14 1822.71 a.JPG GCP-1',
                            '-97.72493114 30.39043935 210.5 2693.14 1822.71 b.JPG GCP-2'])
        self.assertEqual(utm.raw_srs.strip(), 'WGS84 UTM 14N')
        horizontal, full = list(utm.iter_entries())
        self.assertAlmostEqual(horizontal.x, 622498.162, places=2)
        self.assertAlmostEqual(horizontal.y, 3362740.106, places=2)
        self.assertTrue(math.isnan(horizontal.z))
        self.assertAlmostEqual(full.x, horizontal.x, places=6)
        self.assertAlmostEqual(full.z, 210.5, places=6)


if __name__ == '__main__':
    unittest.main()
