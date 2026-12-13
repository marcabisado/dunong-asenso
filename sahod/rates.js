// All payroll rates and rules used by Sahod, in one place. See RATES.md for sources and where else each value appears.
// When a rate changes: update it here, update the guides listed in RATES.md, and change "checked".
window.SAHOD_RATES = {
  checked: '2026-12-13',
  year: 2026,
  // SSS Circular 2024-006 (from Jan 2025, unchanged in 2026): 15% of MSC; employee 5%, employer 10%; MSC above 20,000 goes to MPF
  sss: { eeRate: 0.05, erRate: 0.10, mscMin: 5000, mscMax: 35000, mscStep: 500, regularMax: 20000, ecLow: 10, ecHigh: 30, ecHighFrom: 15000 },
  // PhilHealth (UHC Law, RA 11223): 5% of monthly basic salary, floor 10,000, ceiling 100,000, split 50/50
  philhealth: { rate: 0.05, floor: 10000, ceiling: 100000, eeShare: 0.5 },
  // Pag-IBIG (HDMF Circular 460, Feb 2024): max fund salary 10,000; employee 1% if pay <= 1,500 else 2%; employer 2%
  pagibig: { mfs: 10000, eeLowRate: 0.01, lowLimit: 1500, eeRate: 0.02, erRate: 0.02 },
  // BIR monthly withholding table on compensation (TRAIN Law, RA 10963, Jan 1, 2023 onward): [over, base tax, rate]
  taxMonthly: [[0, 0, 0], [20833, 0, 0.15], [33333, 1875, 0.20], [66667, 8541.80, 0.25], [166667, 33541.80, 0.30], [666667, 183541.80, 0.35]],
  // Annual table, same law: [over, base tax, rate]
  taxAnnual: [[0, 0, 0], [250000, 0, 0.15], [400000, 22500, 0.20], [800000, 102500, 0.25], [2000000, 402500, 0.30], [8000000, 2202500, 0.35]],
  // 13th month pay (PD 851; DOLE Labor Advisory No. 21, s. 2026) and tax exemption of 13th month pay and other benefits (RA 10963)
  thirteenth: { deadline: [2026, 12, 24], taxFreeCap: 90000 },
  // Pag-IBIG MP2: latest declared dividend (for 2025, announced Feb 27, 2026); minimum 500 per payment; 5-year term
  mp2: { rate: 0.0712, rateYear: 2025, history: [[2025, 0.0712], [2024, 0.0710]], min: 500, years: 5 }
};
