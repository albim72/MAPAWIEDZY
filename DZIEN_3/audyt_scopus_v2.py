"""Audyt jakości eksportu Scopus, wersja 2.

Odtwarza wszystkie liczby z raportu v2 i zapisuje plik audyt_scopus_8841_v2.csv.
Użycie:  python audyt_scopus_v2.py <eksport.zip|eksport.csv> [katalog_wyjściowy]
Wymaga: Python 3.9+, pandas.
Numer_rekordu = pozycja w źródłowym CSV liczona od 1 (bez nagłówka).
"""
import re
import sys
import unicodedata
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd


def load(path):
    path = Path(path)
    if path.suffix.lower() == '.zip':
        with ZipFile(path) as z:
            name = next(n for n in z.namelist() if n.endswith('.csv'))
            with z.open(name) as f:
                return pd.read_csv(f, dtype=str, keep_default_na=False)
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def norm_title(t):
    t = unicodedata.normalize('NFKC', t).lower()
    t = re.sub(r'[^\w]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


# Decyzje eksperckie dla grup powtórzonych tytułów (warstwa REVIEW).
# Podstawą są pola eksportu: DOI, tom, zeszyt, strony, autorzy, źródło.
DUP_REVIEW = {
    # grupa: (status, rekord kanoniczny lub None, uzasadnienie)
    'G01': ('duplikat_techniczny', 4487, 'Ten sam tom 9(12), strony 2599-2609; rekord 4374 bez DOI, z jednym autorem i jezykiem undefined'),
    'G02': ('duplikat_techniczny', 5239, 'Ten sam DOI, strony 195-202 i autorzy; rok 2026 przy konferencji ACMSE 2025'),
    'G03': ('duplikat_techniczny', 2669, 'Ten sam DOI (prefiks tjo = Taiwan J Ophthalmol) i autorzy; 6468 to Article in press z blednie przypisanym zrodlem'),
    'G04': ('duplikat_techniczny', 8172, 'PACIS 2024 w dwoch wariantach nazwy zrodla, ci sami autorzy, brak DOI'),
    'G05': ('duplikat_techniczny', 7509, 'PACIS 2024 w dwoch wariantach nazwy zrodla, ci sami autorzy, brak DOI'),
    'G06': ('duplikat_prawdopodobny', 5091, 'Brookings Papers, te same strony 215-292, rozne identyfikatory DOI; znieksztalcone nazwisko w 6377'),
    'G07': ('do_weryfikacji', None, 'Acta Innovations, ten sam tytul w tomach 60 i 61, rozne strony; w 1830 nazwiska przetlumaczone na angielski'),
    'G08': ('powielona_publikacja_do_weryfikacji', None, 'Ci sami autorzy, dwie rozne konferencje (QIQC 2024, SPIE 2025)'),
    'G09': ('powielona_publikacja_do_weryfikacji', None, 'Wspolni autorzy, dwie rozne konferencje IEEE 2025'),
    'G10': ('powielona_publikacja_do_weryfikacji', None, 'Ci sami autorzy, ICIS 2023 i ACIS 2023'),
    'G11': ('wersja_konferencyjna_i_czasopismowa', None, 'PMLR 2024 -> Journal of Learning Analytics 2025'),
    'G12': ('wersja_konferencyjna_i_czasopismowa', None, 'INTERMAG Short Papers 2026 -> IEEE Transactions on Magnetics'),
    'G13': ('rozne_prace', None, 'Dwa rozne komentarze dyskusyjne (inni autorzy, inne strony)'),
}
GROUP_MEMBERS = {
    'G01': (4374, 4487), 'G02': (1729, 5239), 'G03': (2669, 6468), 'G04': (8172, 8263),
    'G05': (7509, 7706), 'G06': (5091, 6377), 'G07': (1830, 4220), 'G08': (6277, 8325),
    'G09': (5850, 5996), 'G10': (8602, 8733), 'G11': (5928, 7824), 'G12': (719, 2003),
    'G13': (3283, 3670),
}


def main(src, outdir='.'):
    df = load(src)
    n = len(df)
    nr = pd.Series(np.arange(1, n + 1), index=df.index)
    blank = df.eq('')
    cited = pd.to_numeric(df['Cited by'], errors='coerce')
    assert cited.notna().all() and (cited >= 0).all() and df['EID'].is_unique
    year = df['Year'].astype(int)
    dtype = df['Document Type']
    out = {}

    # --- 1. podstawy
    out['wymiary'] = df.shape
    out['suma_cytowan'] = int(cited.sum())
    out['puste_pola'] = int(blank.sum().sum())
    out['zera'] = int(cited.eq(0).sum())
    out['rekordy_kompletne'] = int((~blank.any(axis=1)).sum())

    # --- 2. flagi braków
    abstract_missing = df['Abstract'].str.strip().str.lower().isin(['', '[no abstract available]'])
    ca = df['Correspondence Address']
    ca_blank = ca.eq('')
    ca_separators_only = ca.ne('') & ca.str.replace(r'[;\s]', '', regex=True).eq('')

    # --- 3. Index Keywords: zrodlo vs typ dokumentu
    ik_missing = blank['Index Keywords']
    src_stats = df.groupby('Source title')['Index Keywords'].agg(
        n_src='size', ik_miss=lambda s: s.eq('').mean())
    n_src = df['Source title'].map(src_stats['n_src'])
    ik_src = df['Source title'].map(src_stats['ik_miss'])
    big = n_src >= 5
    out['IK_braki_w_zrodlach_n5'] = int((ik_missing & big).sum())
    out['IK_braki_w_zrodlach_n5_zawsze_bez_IK'] = int((ik_missing & big & ik_src.eq(1)).sum())
    out['trafnosc_reguly_wiekszosciowej_zrodlo'] = round(float((ik_missing == (ik_src > 0.5)).mean()), 4)
    ik_type = df.groupby('Document Type')['Index Keywords'].transform(lambda s: s.eq('').mean())
    out['trafnosc_reguly_wiekszosciowej_typ'] = round(float((ik_missing == (ik_type > 0.5)).mean()), 4)

    # --- 4. czas: opoznienie indeksowania (heurystyka EID) i online-first
    eid_num = df['EID'].str.replace('2-s2.0-', '', regex=False).astype(np.int64)
    eid_series = pd.cut(eid_num, [0, 85e9, 86e9, 105e9, 1e13], right=False,
                        labels=['<85', '85', '86', '105'])
    out['EID_seria_wg_roku'] = pd.crosstab(year, eid_series).to_dict()
    late_index = (year <= 2024) & eid_series.isin(['86', '105'])
    for y in (2023, 2024):
        m = year.eq(y)
        out[f'zera_{y}_pozno_zaindeksowane'] = (int((m & late_index).sum()), round(float(cited[m & late_index].eq(0).mean() * 100), 1))
        out[f'zera_{y}_pozostale'] = (int((m & ~late_index).sum()), round(float(cited[m & ~late_index].eq(0).mean() * 100), 1))
    doi_year = pd.to_numeric(df['DOI'].str.extract(r'\.(20\d\d)\.', expand=False), errors='coerce')
    online_first = doi_year.notna() & (doi_year < year)
    out['rok_w_DOI_wczesniejszy_niz_Year'] = int(online_first.sum())
    out['zera_wg_statusu_proc'] = (cited.eq(0).groupby(df['Publication Stage']).mean() * 100).round(1).to_dict()

    # --- 5. koncentracja cytowań a wiek kohorty
    p99 = cited.quantile(.99)
    top1 = cited.ge(p99)
    out['top1_globalnie_wg_roku'] = top1.groupby(year).sum().to_dict()
    old = year.isin([2023, 2024])
    out['2023_2024_udzial_rekordow_proc'] = round(float(old.mean() * 100), 1)
    out['2023_2024_udzial_cytowan_proc'] = round(float(cited[old].sum() / cited.sum() * 100), 1)
    tukey = {}
    for y in sorted(year.unique()):
        c = cited[year.eq(y)]
        if len(c) < 10:
            continue
        q1, q3 = c.quantile([.25, .75])
        thr = q3 + 1.5 * (q3 - q1)
        tukey[int(y)] = (float(thr), int(c.gt(thr).sum()))
    out['tukey_w_roczniku'] = tukey
    pct_cohort = cited.groupby([year, dtype]).rank(pct=True, method='average')
    out['mediana_wszystkie_vs_bez_zer'] = (float(cited.median()), float(cited[cited > 0].median()))

    # --- 6. realistyczny filtr pól rdzeniowych
    core_fields = ['Authors', 'Title', 'Year', 'Source title', 'DOI', 'Author Keywords', 'Affiliations']
    core_missing = blank[core_fields].any(axis=1) | abstract_missing
    out['filtr_rdzeniowy'] = {
        'usuniete': int(core_missing.sum()),
        'usuniete_proc': round(float(core_missing.mean() * 100), 1),
        'utracone_cytowania': int(cited[core_missing].sum()),
        'srednia_pozostalych': round(float(cited[~core_missing].mean()), 2),
        'udzial_usunietych_wg_typu_proc': (core_missing.groupby(dtype).mean() * 100).round(1).to_dict(),
        'udzial_usunietych_wg_roku_proc': (core_missing.groupby(year).mean() * 100).round(1).to_dict(),
    }

    # --- 7. duplikaty
    nt = df['Title'].map(norm_title)
    title_dup_exact = df['Title'].str.lower().duplicated(keep=False)
    title_dup_norm = nt.duplicated(keep=False)
    doi_norm = df['DOI'].str.strip().str.lower()
    doi_dup = doi_norm.ne('') & doi_norm.duplicated(keep=False)
    out['duplikaty_tytul_dokladny'] = (int(title_dup_exact.sum()), int(df.loc[title_dup_exact, 'Title'].str.lower().nunique()))
    out['duplikaty_tytul_znormalizowany'] = (int(title_dup_norm.sum()), int(nt[title_dup_norm].nunique()))
    group_of = {}
    for g, members in GROUP_MEMBERS.items():
        for m in members:
            group_of[m] = g
    found = set(nr[title_dup_norm].tolist())
    assert found == set(group_of), 'Grupy w DUP_REVIEW nie odpowiadaja danym'
    grp = nr.map(group_of).fillna('')
    status = grp.map(lambda g: DUP_REVIEW[g][0] if g else '')
    canon = grp.map(lambda g: DUP_REVIEW[g][1] if g else None)
    redundant = status.isin(['duplikat_techniczny', 'duplikat_prawdopodobny']) & canon.notna() & (nr != canon)
    out['nadmiarowe_rekordy_techniczne'] = int((redundant & status.eq('duplikat_techniczny')).sum())
    out['nadmiarowe_rekordy_z_prawdopodobnymi'] = int(redundant.sum())
    rng = {}
    for g, (st, c, _) in DUP_REVIEW.items():
        if st.startswith('duplikat'):
            cc = cited[nr.isin(GROUP_MEMBERS[g])]
            rng[g] = (int(cc.max()), int(cc.sum()))
    out['cytowania_kanoniczne_min_max'] = rng

    # --- 8. zapis pliku audytu v2
    audit = pd.DataFrame({
        'Numer_rekordu': nr, 'EID': df['EID'], 'Title': df['Title'], 'Year': df['Year'],
        'Document Type': dtype, 'Source title': df['Source title'], 'Cited by': df['Cited by'],
        'DOI': df['DOI'], 'Link': df['Link'], 'Publication Stage': df['Publication Stage'],
        'Puste_pola': blank.sum(axis=1),
        'Nazwy_pustych_pol': blank.apply(lambda r: '; '.join(r.index[r]), axis=1),
        'Zero_cytowan': cited.eq(0), 'Brak_DOI': blank['DOI'], 'Brak_abstraktu': abstract_missing,
        'Brak_Author_Keywords': blank['Author Keywords'], 'Brak_Index_Keywords': ik_missing,
        'Brak_obu_keywords': blank['Author Keywords'] & ik_missing,
        'IK_brak_w_calym_zrodle_n5': ik_missing & big & ik_src.eq(1),
        'Brak_afiliacji': blank['Affiliations'], 'Brak_ID_autora': blank['Author(s) ID'],
        'Jezyk_undefined': df['Language of Original Document'].eq('undefined'),
        'Adres_kor_pusty': ca_blank, 'Adres_kor_tylko_separatory': ca_separators_only,
        'Brak_stron_i_nr_art': blank['Page start'] & blank['Page end'] & blank['Art. No.'],
        'Powtorzony_DOI': doi_dup, 'Powtorzony_tytul_dokladny': title_dup_exact,
        'Powtorzony_tytul_znormalizowany': title_dup_norm,
        'Duplikat_grupa': grp, 'Duplikat_status': status,
        'Duplikat_rekord_kanoniczny': canon.map(lambda x: '' if pd.isna(x) else str(int(x))),
        'Rekord_nadmiarowy': redundant,
        'EID_seria': eid_series.astype(str), 'Pozne_indeksowanie_heur': late_index,
        'Rok_DOI_wczesniejszy_niz_Year': online_first,
        'Percentyl_w_kohorcie_rok_typ': (pct_cohort * 100).round(1),
        'Top_1proc_globalnie': top1,
        'Top_1proc_w_kohorcie_rok_typ': cited.ge(cited.groupby([year, dtype]).transform(lambda s: s.quantile(.99))) & cited.gt(0),
        'Zero_2023_lub_wczesniej': cited.eq(0) & year.le(2023),
    })
    for c in audit.columns:
        if audit[c].dtype == bool:
            audit[c] = audit[c].astype(int)
    out['top1_w_kohorcie_liczba'] = int(audit['Top_1proc_w_kohorcie_rok_typ'].sum())
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    audit.to_csv(outdir / 'audyt_scopus_8841_v2.csv', sep=';', index=False, encoding='utf-8-sig')
    for k, v in out.items():
        print(f'{k}: {v}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '.')
