"""Extract directly recorded 2016 zero physician counts for M235 Track 5.

UW Population Health Institute, County Health Rankings & Roadmaps, 2025 trends.
Use the bundled extract for ordinary builds. For a refresh, pass the original
CSV path or run this script without arguments to download the pinned release.
"""
import csv
import gzip
import hashlib
import io
from pathlib import Path
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
URL = "https://www.countyhealthrankings.org/sites/default/files/media/document/chr_trends_csv_2025.csv"
SHA = "7fb5e26824dff4c7d5128fd279d4cf23de55f2a2e3d10e7e6a5e0ba0ac08a13a"


def extract(data):
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Unexpected CHR release. Verify the source before updating.")
    with gzip.open(ROOT/'panels/data/processed/county_chr_trends.csv.gz', 'rt', newline='') as fp:
        counties = {r['county_fips'] for r in csv.DictReader(fp) if r['year']=='2016'}
    rows = []
    for r in csv.DictReader(io.TextIOWrapper(io.BytesIO(data),encoding='latin1',newline='')):
        if r['yearspan']!='2016' or r['measureid']!='4':
            continue
        fips = r['statecode'].zfill(2)+r['countycode'].zfill(3)
        if fips not in counties or r['numerator'].strip()!='0':
            continue
        population = int(r['denominator'].replace(',',''))
        assert population>0 and not r['rawvalue'].strip()
        rows.append((fips,2016,0,population))
    assert len({r[0] for r in rows})==len(rows)==199
    dest = ROOT/'05-healthcare-access/sources/physician_zeros_2016.csv'
    dest.parent.mkdir(exist_ok=True)
    with dest.open('w',newline='') as fp:
        writer = csv.writer(fp,lineterminator='\n')
        writer.writerow(['county_fips','year','physicians','population'])
        writer.writerows(sorted(rows))


if __name__=='__main__':
    if len(sys.argv)>1:
        extract(Path(sys.argv[1]).read_bytes())
    else:
        with urlopen(URL,timeout=120) as response:
            extract(response.read())
