// All loan rates and rules used by Hiram, in one place. See RATES.md for sources and where else each value appears.
// When a rate changes: update it here, update the guides listed in RATES.md, and change "checked".
window.HIRAM_RATES = {
  checked: '2026-12-17',
  // SEC MC No. 14, s. 2025 (from April 1, 2026): unsecured loans of P10,000 or less, up to 4 months
  sec: { maxAmount: 10000, maxMonths: 4, nominalMonthly: 0.06, effectiveMonthly: 0.12, penaltyMonthly: 0.05, start: '2026-04-01' },
  sss: {
    // SSS Circular 2025-004
    salary:   { rate: 0.08, rateCondonation: 0.10, fee: 0.01, months: 24, minContrib1: 36, minContrib2: 72 },
    // SSS Circular 2025-006
    calamity: { rate: 0.07, rateCondonation: 0.10, fee: 0.01, months: 24, minContrib: 36 },
    mscMin: 5000, mscMax: 20000, mscStep: 500
  },
  pagibig: {
    // HDMF Circular 469 (May 16, 2025); rate per Pag-IBIG CEO statement and loan form
    mpl:      { rateMonthly: 0.014583, maxShare: 0.90, graceMonths: 2, terms: [12, 24, 36], minSavings: 12 },
    // Pag-IBIG Calamity Loan Program; file within 90 days of the state of calamity declaration
    calamity: { rateYearly: 0.0595, maxShare: 0.90, graceMonths: 3, terms: [12, 24, 36], filingDays: 90 }
  }
};
