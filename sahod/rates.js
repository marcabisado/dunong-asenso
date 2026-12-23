// All payroll rates and rules used by Sahod (for employees, /sahod/) AND Kasama (for employers, /kasama/), in one place.
// Both apps load this same file, so a rate is changed once, here. See RATES.md for sources and where else each value appears.
// When a rate changes: update it here, update the guides listed in RATES.md, and change "checked".
window.SAHOD_RATES = {
  checked: '2026-12-23',
  year: 2026,
  // SSS Circular 2024-006 (from Jan 2025, unchanged in 2026): 15% of MSC; employee 5%, employer 10%; MSC above 20,000 goes to MPF
  sss: { eeRate: 0.05, erRate: 0.10, mscMin: 5000, mscMax: 35000, mscStep: 500, regularMax: 20000, ecLow: 10, ecHigh: 30, ecHighFrom: 15000 },
  // PhilHealth (UHC Law, RA 11223): 5% of monthly basic salary, floor 10,000, ceiling 100,000, split 50/50
  philhealth: { rate: 0.05, floor: 10000, ceiling: 100000, eeShare: 0.5 },
  // Pag-IBIG (HDMF Circular 460, Feb 2024): max fund salary 10,000; employee 1% if pay <= 1,500 else 2%; employer 2%
  pagibig: { mfs: 10000, eeLowRate: 0.01, lowLimit: 1500, eeRate: 0.02, erRate: 0.02,
    // When an employer remits (used by Kasama): windows in the month after the period, by the first letter of the registered employer name.
    // [first period it applies to, [[last letter of the group, first day, last day (0 = last day of the month)], ...]]; numbers and symbols use the last group.
    // Pag-IBIG Circular 499-2026 (in effect Aug 21, 2026) replaced the HDMF Circular 275 schedule.
    due: [['2000-01', [['D', 10, 14], ['L', 15, 19], ['Q', 20, 24], ['Z', 25, 0]]], ['2026-08', [['F', 1, 7], ['N', 5, 11], ['Z', 9, 15]]]] },
  // BIR monthly withholding table on compensation (TRAIN Law, RA 10963, Jan 1, 2023 onward): [over, base tax, rate]
  taxMonthly: [[0, 0, 0], [20833, 0, 0.15], [33333, 1875, 0.20], [66667, 8541.80, 0.25], [166667, 33541.80, 0.30], [666667, 183541.80, 0.35]],
  // Annual table, same law: [over, base tax, rate]
  taxAnnual: [[0, 0, 0], [250000, 0, 0.15], [400000, 22500, 0.20], [800000, 102500, 0.25], [2000000, 402500, 0.30], [8000000, 2202500, 0.35]],
  // 13th month pay (PD 851; DOLE Labor Advisory No. 21, s. 2026) and tax exemption of 13th month pay and other benefits (RA 10963)
  thirteenth: { deadline: [2026, 12, 24], taxFreeCap: 90000 },
  // Pag-IBIG MP2: latest declared dividend (for 2025, announced Feb 27, 2026); minimum 500 per payment; 5-year term
  // Kasambahay (RA 10361, Batas Kasambahay; SSS Circular 2024-007). Used by Kasama, and by Sahod's note for a kasambahay.
  // employerPaysAllBelow: a monthly wage under this means the employer pays every contribution and nothing is deducted (Sec. 30).
  // mscMin: the kasambahay SSS table starts lower than the regular one. coverageAfterMonths: SSS, PhilHealth and Pag-IBIG become mandatory.
  // minWage: monthly minimum per region, [id, name, [[effective date, pesos], ...]] from the regional wage orders (nwpc.dole.gov.ph).
  kasambahay: { employerPaysAllBelow: 5000, mscMin: 1000, coverageAfterMonths: 1, minWageChecked: '2026-12-23',
    minWage: [
      ['NCR', 'NCR (Metro Manila)', [['2026-02-07',7800]]],
      ['CAR', 'CAR (Cordillera)', [['2025-12-30',6600],['2027-01-02',7000]]],
      ['I', 'Region I (Ilocos)', [['2026-12-14',7150]]],
      ['II', 'Region II (Cagayan Valley)', [['2026-12-16',7000]]],
      ['III', 'Region III (Central Luzon)', [['2025-10-30',6500],['2026-12-30',7500]]],
      ['IVA', 'Region IV-A (Calabarzon)', [['2026-10-26',7500]]],
      ['IVB', 'Region IV-B (MIMAROPA)', [['2026-01-01',7000]]],
      ['V', 'Region V (Bicol)', [['2025-04-05',6000]]],
      ['VI', 'Region VI (Western Visayas)', [['2026-11-20',7000]]],
      ['VII', 'Region VII (Central Visayas)', [['2026-10-14',7500]]],
      ['VIIIa', 'Region VIII: lungsod at 1st class na bayan', [['2025-12-08',6400]]],
      ['VIIIb', 'Region VIII: ibang bayan', [['2025-12-08',5800]]],
      ['IXa', 'Region IX: lungsod at 1st class na bayan', [['2026-05-20',6000]]],
      ['IXb', 'Region IX: ibang bayan', [['2026-05-20',5500]]],
      ['X', 'Region X (Northern Mindanao)', [['2026-01-16',6500]]],
      ['XI', 'Region XI (Davao)', [['2026-03-13',6500]]],
      ['XII', 'Region XII (SOCCSKSARGEN)', [['2026-11-22',6450]]],
      ['XIII', 'Region XIII (Caraga)', [['2026-01-03',6500]]],
      ['BARMM', 'BARMM', [['2026-01-08',5500]]],
      ['NIRa', 'Negros Occidental', [['2026-11-20',7000]]],
      ['NIRb', 'Negros Oriental at Siquijor', [['2026-10-14',7500]]]
    ] },
  mp2: { rate: 0.0712, rateYear: 2025, history: [[2025, 0.0712], [2024, 0.0710]], min: 500, years: 5 }
};
