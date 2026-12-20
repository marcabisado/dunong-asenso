# Internal links between guide groups ("Basahin din" / "Read next"), added at the end of a guide's body, before the FAQ.
# Used by gen.py, pera_gen.py and costing_gen.py: call add_links(GUIDES). Keys are Tagalog slugs.
# Hand-made pages (5-6, sari-sari store, etc.) have the same kind of paragraph written into their HTML.
LINKS={
 'sss-salary-loan':(
  'Kulang ang 36 na hulog, o maliit na halaga lang ang kailangan? Tingnan ang <a href="/guides/sss-loanlite-emergency-at-pension-loan/">SSS LoanLite at Emergency Loan</a>, na kailangan lang ng 12 at 18 na hulog. Para sa lahat ng opsyon, basahin ang <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">listahan ng pautang ng gobyerno</a>.',
  'Short of 36 contributions, or need only a small amount? See <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/">SSS LoanLite and the Emergency Loan</a>, which need only 12 and 18 contributions. For every option, read the <a href="/guides/en/government-loans-philippines-2026/">list of government loans</a>.'),
 'pag-ibig-multi-purpose-loan':(
  'Kung pambili o pagpapagawa ng bahay ang kailangan, mas mura ang <a href="/guides/pag-ibig-housing-loan-at-4ph/">Pag-IBIG housing loan</a> (3% sa Expanded 4PH) kaysa MPL. Para sa iba pang opsyon, basahin ang <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">listahan ng pautang ng gobyerno</a>.',
  'If the money is for buying or building a home, the <a href="/guides/en/pag-ibig-housing-loan-2026-guide/">Pag-IBIG housing loan</a> (3% under Expanded 4PH) is cheaper than the MPL. For other options, read the <a href="/guides/en/government-loans-philippines-2026/">list of government loans</a>.'),
 'calamity-loan-sss-at-pag-ibig':(
  'Iba pang tulong kapag may kalamidad: ang <a href="/guides/sss-loanlite-emergency-at-pension-loan/#elp">SSS Emergency Loan</a>, ang <a href="/guides/mga-loan-ng-gsis-2026/#emergency">GSIS Emergency Loan</a> para sa empleyado ng gobyerno, ang 0% na <a href="/guides/pautang-para-sa-magsasaka-at-mangingisda/#recover">Agri-RECOVER</a> para sa magsasaka at mangingisda, at ang <a href="/guides/pautang-pang-negosyo-ng-gobyerno/#sbcorp">Enterprise Rehabilitation Financing</a> ng SB Corp para sa negosyo.',
  'Other help after a calamity: the <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/#elp">SSS Emergency Loan</a>, the <a href="/guides/en/gsis-loans-2026-guide/#emergency">GSIS Emergency Loan</a> for government employees, the 0% <a href="/guides/en/farmer-and-fisherfolk-loans-philippines/#recover">Agri-RECOVER</a> for farmers and fishers, and SB Corp\'s <a href="/guides/en/government-business-loans-philippines/#sbcorp">Enterprise Rehabilitation Financing</a> for businesses.'),
 'sss-retirement-pension':(
  'Kapag pensioner ka na at kailangan ng pera, may <a href="/guides/sss-loanlite-emergency-at-pension-loan/#pension">SSS Pension Loan</a> (10% kada taon, hanggang ₱300,000) na hindi kailangang isangla ang ATM.',
  'Once you are a pensioner and need cash, the <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/#pension">SSS Pension Loan</a> (10% a year, up to ₱300,000) does not require pawning your ATM card.'),
 'paano-maging-debt-free':(
  'Kung kailangan mong umutang ulit, unahin ang mas mura: ang <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">pautang ng gobyerno</a> ay 0% hanggang 10% lang kada taon, malayo sa lending app at 5-6.',
  'If you must borrow again, start with the cheapest: <a href="/guides/en/government-loans-philippines-2026/">government loans</a> cost 0% to 10% a year, far below lending apps and 5-6.'),
 'debt-consolidation-pagsamahin-ang-utang':(
  'Mga mas murang loan na puwedeng gamitin sa pagsasama ng utang: <a href="/guides/sss-salary-loan/">SSS Salary Loan</a> at <a href="/guides/sss-loanlite-emergency-at-pension-loan/">LoanLite</a>, ang <a href="/guides/mga-loan-ng-gsis-2026/#flex">GSIS MPL Flex</a> para sa empleyado ng gobyerno, at ang <a href="/guides/sss-loanlite-emergency-at-pension-loan/#conso">SSS Conso Loan</a> kung past due na ang utang mo sa SSS.',
  'Cheaper loans you can use to consolidate debt: the <a href="/guides/en/sss-salary-loan-guide/">SSS Salary Loan</a> and <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/">LoanLite</a>, <a href="/guides/en/gsis-loans-2026-guide/#flex">GSIS MPL Flex</a> for government employees, and the <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/#conso">SSS Conso Loan</a> if your SSS loans are past due.'),
 'hindi-makabayad-ng-utang':(
  'Kung SSS loan ang hindi mo nabayaran, may <a href="/guides/sss-loanlite-emergency-at-pension-loan/#conso">SSS Conso Loan</a> na binubura ang multa kapag nabayaran ang principal at interes, at puwedeng hulugan hanggang 60 buwan.',
  'If it is an SSS loan you could not pay, the <a href="/guides/en/sss-loanlite-emergency-and-pension-loans/#conso">SSS Conso Loan</a> waives penalties once principal and interest are paid, with installments of up to 60 months.'),
 'magkano-ang-emergency-fund':(
  'Habang binubuo pa ang emergency fund, alamin kung aling <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">pautang ng gobyerno</a> ang puwede sa iyo, para hindi ka mapilitang lumapit sa lending app kapag may biglaang gastos.',
  'While you build your emergency fund, find out which <a href="/guides/en/government-loans-philippines-2026/">government loans</a> you qualify for, so a sudden expense does not push you to a lending app.'),
 'break-even-ng-food-business':(
  'Kung uutang para palakihin ang negosyo, ilagay ang break-even sa isang <a href="/guides/simpleng-business-plan-para-sa-loan/">simpleng business plan</a>, at tingnan ang <a href="/guides/pautang-pang-negosyo-ng-gobyerno/">pautang pang-negosyo ng gobyerno</a>.',
  'If you will borrow to grow the business, put your break-even into a <a href="/guides/en/simple-business-plan-template-for-loans/">simple business plan</a>, and see the <a href="/guides/en/government-business-loans-philippines/">government business loans</a>.'),
 'paano-mag-costing-ng-produktong-pagkain':(
  'Ang costing na ito ang batayan ng bahaging "kita kada buwan" sa <a href="/guides/simpleng-business-plan-para-sa-loan/">business plan para sa loan</a>, kung kailangan mo ng puhunan mula sa <a href="/guides/pautang-pang-negosyo-ng-gobyerno/">P3, SB Corp o DOST</a>.',
  'This costing is the basis of the "monthly income" part of a <a href="/guides/en/simple-business-plan-template-for-loans/">business plan for a loan</a>, if you need capital from <a href="/guides/en/government-business-loans-philippines/">P3, SB Corp or DOST</a>.'),
}
def _para(t,en): return '\n<p><b>'+('Read next:' if en else 'Basahin din:')+'</b> '+t+'</p>\n'
def add_links(guides):
    for g in guides:
        if isinstance(g,tuple):            # gen.py: (tl_dict, en_dict) with 'slug' and 'body'
            tl,en=g
            if tl.get('slug') in LINKS and 'Basahin din:' not in tl['body']:
                a,b=LINKS[tl['slug']]; tl['body']+=_para(a,False); en['body']+=_para(b,True)
        elif g.get('tl_slug') in LINKS:    # pera_gen.py / costing_gen.py
            a,b=LINKS[g['tl_slug']]
            for k,t,isen in (('tl',a,False),('en',b,True)):
                if k in g and 'body' in g[k] and t not in g[k]['body']: g[k]['body']+=_para(t,isen)
