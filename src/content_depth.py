"""Unique, market-specific explanations used on the homepage and high-traffic calculators.

All fee figures are computed from the existing rate files via markets.compute().
This module does not change or re-verify rates. VERIFIED remains 26 October 2026.
"""
from markets import compute, VERIFIED, MARKETS
from site_helpers import money, pct

V = VERIFIED  # '2026-10-26'
V_HUMAN = '26 October 2026'


def _take(row):
    price = row['price']
    total = row['r']['total']
    return total, (100.0 * total / price) if price else 0.0


def _snapshot_rows():
    """Documented worked examples already used on each calculator, recomputed here."""
    rows = [
        dict(
            market='TikTok Shop Philippines',
            href='tiktok-shop/philippines/',
            setup='Marketplace, Womenswear & Underwear, ₱499, no buyer shipping, not in a new-seller or Order Processing Fee exemption.',
            price=499, cur='PHP',
            r=compute('tiktok-shop-ph', sel='Womenswear & Underwear', price=499, cost=180),
            stack='Commission + 2.24% transaction fee + Shipping Service Fee (5.5%, ₱100 cap) + ₱5 Order Processing Fee + 1.5% Seller Growth Fee, all VAT-inclusive.',
        ),
        dict(
            market='TikTok Shop Malaysia',
            href='tiktok-shop/malaysia/',
            setup='Marketplace, Beauty & Personal Care › Skincare, RM 39.90, rates in force from 31 October 2026, no BXP, no buyer shipping.',
            price=39.90, cur='MYR',
            r=compute('tiktok-shop-my', sel='Beauty & Personal Care › Skincare', period='new', price=39.90, cost=12),
            stack='Category commission + 3.78% transaction fee + RM 0.54 Platform Support Fee.',
        ),
        dict(
            market='Ozon (Russia)',
            href='ozon/',
            setup='FBO, Красота и гигиена › Косметика для ухода (52% above 300 ₽), 1 500 ₽, 1.5 L, Moscow → Moscow logistics, acquiring left at 0.',
            price=1500, cur='RUB',
            r=compute('ozon', price=1500, cost=450, vol=1.5),
            stack='Category/price-band commission + cluster logistics + 25 ₽ last-mile. Acquiring is not a published public percentage, so it is omitted unless you type it in.',
        ),
        dict(
            market='Wildberries (Russia)',
            href='wildberries/',
            setup='FBW, Одежда › Футболки (43.5% КВВ), 1 500 ₽, 1.5 L, warehouse coefficient 170%. Acquiring left at 0.',
            price=1500, cur='RUB',
            r=compute('wildberries', price=1500, cost=450, vol=1.5, coef=170),
            stack='Subject КВВ + volume logistics × warehouse coefficient. Acquiring is omitted unless you type it in.',
        ),
        dict(
            market='Yandex Market (Russia)',
            href='yandex-market/',
            setup='Default face-care category, 1 500 ₽, 1.5 L, weekly payout, calculator defaults for fulfilment.',
            price=1500, cur='RUB',
            r=compute('yandex-market', price=1500, cost=450, vol=1.5),
            stack='Placement and the fulfilment/payment lines the official tables publish for that model. Confirm payout frequency and the 42% low-price tariff if they apply to you.',
        ),
    ]
    return rows


def home_depth_html():
    rows = _snapshot_rows()
    trs = []
    for row in rows:
        total, take = _take(row)
        trs.append(
            f"<tr><td><a href=\"{row['href']}\">{row['market']}</a></td>"
            f"<td>{row['setup']}</td>"
            f"<td class='n'>{money(row['price'], row['cur'])}</td>"
            f"<td class='n'>{money(total, row['cur'])}</td>"
            f"<td class='n'><b>{take:.1f}%</b></td>"
            f"<td>{row['stack']}</td></tr>"
        )
    n_markets = len(MARKETS)
    n_cats = sum(len(m['selector']['options']) for m in MARKETS.values())
    table = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th>Calculator</th><th>Assumptions for this row</th><th class='n'>Price</th>"
        "<th class='n'>Platform fees</th><th class='n'>Take on price</th>"
        "<th>Fee stack in this example</th></tr></thead><tbody>"
        + ''.join(trs) + "</tbody></table></div>"
    )
    return f'''
<section class="s" id="how-sellerfee-works">
<div class="wrap">
<p class="eyebrow">Method</p>
<h2 class="h2">How these calculators work, and where they stop</h2>
<p>SellerFee is a set of fee and profit calculators for people who sell on marketplaces. Each page loads the official category tables we have on file, applies the published formula for that market, and shows every modelled fee, the payout and the margin. There are {n_markets} live calculators and {n_cats:,} category (or subject) rows in the rate files. The figures in the tools are estimates. Your seller centre remains the source of truth for your account.</p>

<h3>How to use a calculator</h3>
<ol>
<li>Open the market you actually sell on — fees are not interchangeable across countries or platforms.</li>
<li>Pick the category and store or fulfilment type that match the listing (Marketplace or Mall, FBO or FBS, and so on).</li>
<li>Enter the selling price, any seller-funded discount, product cost, and buyer-paid shipping if the fee base includes it.</li>
<li>Turn on programmes that apply to you (new-seller commission waiver, BXP, Order Processing Fee exemption, warehouse coefficient, and similar). Leave them off if you are not in the programme.</li>
<li>If your settlement shows a different rate, edit the figure under “Fee rates used”. The official table is the default, not a lock.</li>
</ol>
<p>The result is a line-by-line fee list, the payout after those fees, and profit after the product cost and any extra costs you typed in (your own shipping, affiliate commission, packaging, ads). Platform-funded vouchers do not reduce your fees or payout in the models that follow the official rules.</p>

<h3>How we handle rates</h3>
<ul>
<li><b>Official sources only.</b> Every live rate comes from the platform’s own seller help or official file. If we cannot verify a market from those sources, we do not publish a calculator for it (Amazon and eBay are in that queue).</li>
<li><b>Two dates on every calculator.</b> “Rates verified {V_HUMAN}” is the last time we checked the official rate cards used in the maths. “Content updated” is when the explanation on the page last changed. A clearer article does not mean the fees were re-verified that day.</li>
<li><b>Editable rates.</b> When a platform publishes a rate but not a complete formula, or when your contract differs, the rate field is editable. We say so on the page.</li>
<li><b>No invented figures.</b> Unpublished percentages (for example a public Ozon or Wildberries acquiring rate) are left blank for you to fill in from your contract or payout report.</li>
</ul>
<p>The source list and verification date for each market are listed on that calculator. The method is also summarised on the <a href="about/">about page</a>.</p>

<h3>What the default total leaves out</h3>
<p>Unless a page explicitly models them, the default total does not include advertising or campaign co-funding, penalties, warehouse storage beyond a noted exception, return logistics beyond a noted exception, or account-specific waivers that never appear on the public rate card. Logistics examples use the route, volume and coefficient stated on that page; a different warehouse or destination will change the result. Always check one real settlement or payout report against the calculator before you reprice a catalogue.</p>

<h3 id="fee-snapshot">Worked fee snapshot (not a like-for-like ranking)</h3>
<p>These rows reuse the default worked examples already shown on each calculator, with rates last verified {V_HUMAN}. They are <b>not</b> a ranking of platforms: the categories, currencies, fulfilment models and included fee lines are different, and some markets (especially Russian FBO/FBW beauty or apparel) have very high published commissions on mid-price goods. The point is to show how each fee stack adds up under stated assumptions, then to send you to the calculator where you can change those assumptions.</p>
{table}
<p class="muted">Take on price = platform fees in that example ÷ selling price. Product cost affects profit, not this take-rate column. Open a row’s calculator to edit category, fulfilment, volume or exemptions.</p>

<h3>How to check a result against a settlement</h3>
<ol>
<li>Pick one delivered order in Seller Center (or the payout report for Ozon, Wildberries or Yandex Market).</li>
<li>Write down the item subtotal after your discount, buyer-paid shipping, and each named fee line.</li>
<li>Enter the same inputs in the matching calculator, with the same category and store type.</li>
<li>Compare each fee line, not only the total. If one line differs, check the base (shipping included or not, cap applied or not) and whether an exemption applied to that order.</li>
</ol>
<p>For TikTok Shop settlements there is a longer walkthrough in <a href="guides/read-tiktok-shop-settlement-check-fees/">how to read a settlement and check the fees</a>.</p>
</div>
</section>
'''


def ph_depth_html():
    prices = (99, 149, 199, 299, 499, 999, 1900, 5000)
    rows = []
    for p in prices:
        r = compute('tiktok-shop-ph', sel='Womenswear & Underwear', price=p)
        f = r['fee']
        take = 100.0 * r['total'] / p
        opf_pct = 100.0 * f['opf'] / p
        rows.append(
            f"<tr><td class='n'>{money(p, 'PHP')}</td>"
            f"<td class='n'>{money(f['commission'], 'PHP')}</td>"
            f"<td class='n'>{money(f['tx'], 'PHP')}</td>"
            f"<td class='n'>{money(f['ssf'], 'PHP')}</td>"
            f"<td class='n'>{money(f['opf'], 'PHP')} ({opf_pct:.2f}%)</td>"
            f"<td class='n'>{money(f['growth'], 'PHP')}</td>"
            f"<td class='n'><b>{money(r['total'], 'PHP')}</b></td>"
            f"<td class='n'><b>{take:.1f}%</b></td></tr>"
        )
    table = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th class='n'>Price</th><th class='n'>Commission 7.3%</th><th class='n'>Transaction 2.24%</th>"
        "<th class='n'>Shipping Service Fee 5.5%</th><th class='n'>Order Processing Fee</th>"
        "<th class='n'>Growth 1.5%</th><th class='n'>All five fees</th><th class='n'>Take on price</th>"
        "</tr></thead><tbody>" + ''.join(rows) + "</tbody></table></div>"
    )
    # cap threshold: SSF 5.5% hits 100 at 100/0.055
    cap_at = 100 / 0.055
    r499 = compute('tiktok-shop-ph', sel='Womenswear & Underwear', price=499, cost=180)
    return f'''
<h2 id="limits">Assumptions, limitations and how to check a settlement</h2>
<p>The calculator uses the official TikTok Shop Philippines fee overview we last verified on {V_HUMAN}, with the official figures re-fetched on 21 November 2026 (unchanged). Editorial notes on this page were last reviewed on 3 December 2026; that is not a new rate verification.</p>

<h3>What we assume</h3>
<ul>
<li><b>Local published tables.</b> Marketplace and Mall commission, the 2.24% transaction fee, the 5.5%/5% Shipping Service Fee with a ₱100-per-item cap, the ₱5 Order Processing Fee, and the 1%/1.5% Seller Growth Fee, all VAT-inclusive as TikTok publishes them.</li>
<li><b>Bases.</b> Commission, Shipping Service Fee and Seller Growth Fee are applied to item price minus seller-funded discount. The growth-fee base is our assumption: TikTok’s overview states the rate but not the base; check one settlement line (growth fee ÷ discounted item subtotal should be 1% or 1.5%). The transaction fee is applied to the discounted item subtotal plus buyer-paid shipping, the base TikTok described from July 2026.</li>
<li><b>Exemptions are off until you turn them on.</b> New-seller 0% commission, the following-month Order Processing Fee holiday for new sellers, and the first 50 orders each month for existing sellers are optional switches. The table below assumes none of those apply, so you see the full published stack.</li>
<li><b>Kids' Fashion and Pet Supplies</b> are not named on TikTok’s Seller Growth Fee list; the calculator assumes 1.5%, matching our earlier note under the category table.</li>
</ul>

<h3>What this calculator does not include</h3>
<ul>
<li>Advertising, campaign co-funding, affiliate or creator commission (enter creator commission in the calculator if you pay it), penalties, or warehouse and third-party logistics bills outside TikTok’s seller-fee overview.</li>
<li>The Order Processing Fee on an order that is later returned: TikTok does not refund the ₱5 after a successful delivery.</li>
<li>Account-specific contracts or unpublished promotions. If your settlement disagrees, edit the rate fields.</li>
</ul>

<h3>How the ₱5 Order Processing Fee changes the take rate</h3>
<p>The four percentage fees scale with price (the Shipping Service Fee stops rising once 5.5% of the discounted item price reaches ₱100, at about {money(cap_at, 'PHP')} for Marketplace). The ₱5 fee does not scale. On a ₱499 Womenswear Marketplace order with no discount or exemption — the same example as above — TikTok keeps {money(r499['total'], 'PHP')}, or {r499['total']/499*100:.1f}% of the price, of which ₱5 is a fixed slice. At low prices that slice is a large share of the sale; at high prices the cap on the Shipping Service Fee matters more than the ₱5.</p>
{table}
<p class="muted">Category fixed as Marketplace Womenswear &amp; Underwear (7.3% commission, 1.5% growth fee), quantity 1, no seller discount, no buyer shipping, no exemptions. Rates verified {V_HUMAN}. Change any of those inputs in the calculator above.</p>

<h3>How to check this against a Philippines settlement</h3>
<ol>
<li>Open one successfully delivered order in TikTok Shop Seller Center and note the item subtotal after your discount, buyer-paid shipping, and each fee line: commission, transaction fee, Shipping Service Fee, Order Processing Fee, Seller Growth Fee.</li>
<li>Enter the same price, discount, category, store type and shipping in this calculator. Turn on the Order Processing Fee exemption if this order was one of your first 50 in the month, or if you were in the new-seller holiday.</li>
<li>For the growth fee, divide the settlement line by the discounted item subtotal. You should get 1% or 1.5% for that category. If you do not, edit the growth rate or tell us — the official overview still does not state the base.</li>
<li>For the Shipping Service Fee, check whether the ₱100 cap applied. For the transaction fee, check whether buyer-paid shipping was in the base.</li>
</ol>
<p>A longer, general walkthrough is in <a href="../../guides/read-tiktok-shop-settlement-check-fees/">how to read a TikTok Shop settlement</a>. The Philippines-only growth fee is explained in the <a href="../../guides/tiktok-shop-philippines-seller-growth-fee/">Seller Growth Fee guide</a>.</p>
'''


def ozon_depth_html():
    fbo = compute('ozon', price=1500, cost=450, vol=1.5)
    fbs = compute('ozon', store='fbs', price=1500, cost=450, vol=1.5)
    rfbs = compute('ozon', store='rfbs', price=1500, cost=450, vol=1.5)
    vols = (0.5, 1.0, 1.5, 3.0, 5.0, 10.0)
    vrows = []
    for v in vols:
        r = compute('ozon', price=1500, cost=450, vol=v)
        vrows.append(
            f"<tr><td class='n'>{v:g} L</td>"
            f"<td class='n'>{money(r['fee']['oz_comm'], 'RUB')}</td>"
            f"<td class='n'>{money(r['fee']['oz_log'], 'RUB')}</td>"
            f"<td class='n'>{money(r['fee']['oz_mile'], 'RUB')}</td>"
            f"<td class='n'><b>{money(r['total'], 'RUB')}</b></td>"
            f"<td class='n'><b>{100.0 * r['total'] / 1500:.1f}%</b></td>"
            f"<td class='n'>{money(r['profit'], 'RUB')}</td></tr>"
        )
    vtable = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th class='n'>Volume</th><th class='n'>Commission</th><th class='n'>Logistics</th>"
        "<th class='n'>Last-mile</th><th class='n'>Total fees</th><th class='n'>Take on price</th>"
        "<th class='n'>Profit after 450 ₽ cost</th></tr></thead><tbody>"
        + ''.join(vrows) + "</tbody></table></div>"
    )
    return f'''
<h2 id="limits">Assumptions, limitations and how to check a payout</h2>
<p>Rates in this calculator were last verified on {V_HUMAN}: commission from Ozon’s category XLSX in force from 28 August 2026, logistics from the FBO/FBS XLSX in force from 30 October 2026 (those logistics figures were rechecked on 21 November 2026 and were unchanged). The notes below were added on 3 December 2026 and do not re-verify the tariffs.</p>

<h3>What we assume in the default example</h3>
<ul>
<li>Category <i lang="ru">Красота и гигиена › Косметика для ухода</i>, unit price 1 500 ₽ (the &gt;300 ₽ band, 52% commission), volume 1.5 L, Moscow → Moscow cluster pair, last-mile 25 ₽, FBO processing not applicable, acquiring left at 0.</li>
<li>Commission is charged on the seller price including VAT and your discounts, at the rate in force when the order is placed, once the item is delivered — as Ozon describes it.</li>
<li>Logistics tariffs are the published cluster × volume bucket × price-band cells, and Ozon says they are fixed for 60 days from the supply request. Unknown clusters use the universal (“default”) tariff sheet.</li>
</ul>

<h3>FBO vs FBS vs realFBS on the same item</h3>
<p>For that 1 500 ₽, 1.5 L cosmetics example, FBO fees total {money(fbo['total'], 'RUB')} ({100.0 * fbo['total'] / 1500:.1f}% of the price). FBS is {money(fbs['total'], 'RUB')} — the difference is the processing fee (typically 10 ₽) when the Moscow clusters match. realFBS is {money(rfbs['total'], 'RUB')} ({100.0 * rfbs['total'] / 1500:.1f}%), because you deliver the order yourself and Ozon’s logistics and last-mile drop out; only the category commission remains. realFBS is cheaper in this model only if your own delivery costs less than the logistics + last-mile + processing you would have paid Ozon. Type those costs into “Other costs” before you treat realFBS as a saving.</p>

<h3>How volume moves logistics (FBO, same 1 500 ₽ item)</h3>
<p>Commission and last-mile stay put when only volume changes. Logistics steps through the official volume buckets on the Moscow → Moscow, &gt;300 ₽ column. This is why a bulky low-price unit can lose money even when the commission band looks familiar.</p>
{vtable}
<p class="muted">Same category and route as the worked example; acquiring still 0. Change the origin/destination clusters in the calculator if you ship between other regions — the universal tariff is only the fallback.</p>

<h3>What this calculator does not include</h3>
<p>As already flagged above: non-local FBO markup (0–8%), FBO Fresh, FBO PVZ (−3 pp until 1 December 2026), Fashion new-seller 27%, realFBS motorbike &gt;500k ₽, returns, forced storage (2.50 ₽/L/day) and other storage, and acquiring unless you enter it. Your contract may also use a different processing fee than 10 ₽.</p>

<h3>How to check this against an Ozon payout report</h3>
<ol>
<li>Open one delivered item and write down the seller price, fulfilment model, volume, origin and destination clusters, and each charge: commission, logistics, last-mile, processing, acquiring, extras.</li>
<li>Select the same product type, price and model in this calculator, and set the same clusters and volume.</li>
<li>If acquiring appears on the report and we left it at 0, enter that percentage. If logistics disagrees, check whether Ozon applied the universal tariff or a 60-day locked tariff from an earlier supply request.</li>
<li>Commission should match the price-band cell for that product type. If it does not, the listing may be in a different product type than you think.</li>
</ol>
'''


def wb_depth_html():
    fbw = compute('wildberries', price=1500, cost=450, vol=1.5, coef=170)
    fbs = compute('wildberries', store='fbs', price=1500, cost=450, vol=1.5, coef=170)
    dbs = compute('wildberries', store='dbs', price=1500, cost=450, vol=1.5, coef=170)
    vols = (0.2, 0.55, 1.0, 1.5, 1.8, 5.0, 10.0)
    vrows = []
    for v in vols:
        r = compute('wildberries', price=1500, cost=450, vol=v, coef=170)
        vrows.append(
            f"<tr><td class='n'>{v:g} L</td>"
            f"<td class='n'>{money(r['fee']['wb_comm'], 'RUB')}</td>"
            f"<td class='n'>{money(r['fee']['wb_log'], 'RUB')}</td>"
            f"<td class='n'><b>{money(r['total'], 'RUB')}</b></td>"
            f"<td class='n'><b>{100.0 * r['total'] / 1500:.1f}%</b></td>"
            f"<td class='n'>{money(r['profit'], 'RUB')}</td></tr>"
        )
    vtable = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th class='n'>Volume</th><th class='n'>КВВ (FBW 43.5%)</th><th class='n'>Logistics at 170%</th>"
        "<th class='n'>Total fees</th><th class='n'>Take on price</th>"
        "<th class='n'>Profit after 450 ₽ cost</th></tr></thead><tbody>"
        + ''.join(vrows) + "</tbody></table></div>"
    )
    coefs = (100, 150, 170, 200)
    crows = []
    for c in coefs:
        r = compute('wildberries', price=1500, cost=450, vol=1.5, coef=c)
        crows.append(
            f"<tr><td class='n'>{c}%</td>"
            f"<td class='n'>{money(r['fee']['wb_log'], 'RUB')}</td>"
            f"<td class='n'>{money(r['total'], 'RUB')}</td>"
            f"<td class='n'>{money(r['profit'], 'RUB')}</td></tr>"
        )
    ctable = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th class='n'>Warehouse coefficient</th><th class='n'>Logistics on 1.5 L</th>"
        "<th class='n'>Total fees</th><th class='n'>Profit after 450 ₽ cost</th>"
        "</tr></thead><tbody>" + ''.join(crows) + "</tbody></table></div>"
    )
    return f'''
<h2 id="limits">Assumptions, limitations and how to check a payout</h2>
<p>Rates in this calculator were last verified on {V_HUMAN}: КВВ from the official PDF in force from 7 July 2026, logistics from seller instructions updated 19 October 2026 (the 46+14 ₽/L formula and the 170% warehouse coefficient in force from 15 August 2026). The notes below were added on 3 December 2026 and do not re-verify those files. FBS speed discounts still come from a secondary source (Kommersant, 7 October 2026) and should be confirmed in your account.</p>

<h3>What we assume in the default example</h3>
<ul>
<li>Subject <i lang="ru">Одежда › Футболки</i>: FBW 43.5%, FBS 48%, DBS 45%.</li>
<li>Unit price 1 500 ₽, volume 1.5 L, warehouse coefficient 170% (the published coefficient for ordinary WB warehouses since 15 August 2026). Acquiring left at 0 because no public fixed percentage is published.</li>
<li>Logistics follows the official steps to 1 L, then 46 ₽ for the first litre plus 14 ₽ per extra litre, multiplied by the coefficient. Reverse delivery is not included in the default total.</li>
</ul>

<h3>FBW vs FBS vs DBS on the same item</h3>
<p>For that T-shirt example, FBW fees total {money(fbw['total'], 'RUB')} ({100.0 * fbw['total'] / 1500:.1f}% of the price). FBS without a speed discount is {money(fbs['total'], 'RUB')} ({100.0 * fbs['total'] / 1500:.1f}%), because КВВ is higher. DBS is {money(dbs['total'], 'RUB')} ({100.0 * dbs['total'] / 1500:.1f}%) — commission only, so it is cheaper in this model only if your own delivery costs less than WB logistics. Enter those costs before you treat DBS as a saving.</p>

<h3>How volume and the warehouse coefficient move the result (FBW)</h3>
<p>КВВ does not change with volume. Logistics does. The 0.55 L and 1.8 L rows below are the official worked examples already used in the formula section; the others use the same published formula at 170%.</p>
{vtable}
<p>If your warehouse is not on the 170% coefficient (oversize is often 100%; some locations differ), the logistics line moves even when volume is unchanged:</p>
{ctable}
<p class="muted">Same 1 500 ₽ T-shirt, 1.5 L, FBW, acquiring 0. Set the coefficient in the calculator to the figure in your WB “rates” cabinet.</p>

<h3>What this calculator does not include</h3>
<p>As already flagged: oversize clamp (1 000–3 000 ₽, 100% coefficient), reverse logistics, return-to-pickup-point fees (25 ₽ + 4 ₽/L above 1 L), storage, and acquiring unless you enter it. FBS −5 / −3.5 pp speed discounts are optional and cited from a secondary source.</p>

<h3>How to check this against a Wildberries report</h3>
<ol>
<li>Open one sold item and write down the subject, scheme (FBW, FBS or DBS), sale price, volume, warehouse coefficient, КВВ, logistics, and any acquiring or return fees.</li>
<li>Select the same subject and scheme here, and enter the same price, volume and coefficient.</li>
<li>КВВ as a percentage should match the PDF row for that subject and scheme. Logistics should match the official formula at your coefficient. If FBS speed discounts were applied in the cabinet, turn on the matching option (and treat it as unconfirmed until you see it on the official fee screen).</li>
</ol>
'''


def russia_hub_depth_html():
    oz = compute('ozon', price=1500, cost=450, vol=1.5)
    wb = compute('wildberries', price=1500, cost=450, vol=1.5, coef=170)
    ym = compute('yandex-market', price=1500, cost=450, vol=1.5)
    def row(name, href, setup, r, cur='RUB'):
        take = 100.0 * r['total'] / 1500
        return (
            f"<tr><td><a href=\"{href}\">{name}</a></td><td>{setup}</td>"
            f"<td class='n'>{money(r['total'], cur)}</td>"
            f"<td class='n'><b>{take:.1f}%</b></td>"
            f"<td class='n'>{money(r['profit'], cur)}</td></tr>"
        )
    table = (
        "<div class=\"tablewrap\"><table class=\"tbl\"><thead><tr>"
        "<th>Calculator</th><th>Default example used here</th>"
        "<th class='n'>Platform fees on 1 500 ₽</th><th class='n'>Take on price</th>"
        "<th class='n'>Profit after 450 ₽ cost</th></tr></thead><tbody>"
        + row('Ozon', '../ozon/',
              'FBO, care cosmetics (52% above 300 ₽), 1.5 L, Moscow → Moscow, acquiring 0.', oz)
        + row('Wildberries', '../wildberries/',
              'FBW, T-shirts (43.5% КВВ), 1.5 L, warehouse coefficient 170%, acquiring 0.', wb)
        + row('Yandex Market', '../yandex-market/',
              'Default face-care category, 1.5 L, weekly payout, calculator fulfilment defaults.', ym)
        + "</tbody></table></div>"
    )
    return f'''
<section class="s" id="compare">
<div class="wrap">
<h2 class="h2">How the three fee stacks differ</h2>
<p>Ozon, Wildberries and Yandex Market all split commission (or placement) from logistics, and all offer a fulfilled-by-the-platform model plus at least one self-ship model. They do not use the same category trees, the same volume rules, or the same published extras, so you cannot convert a percentage from one cabinet into another. The calculators keep the official tables separate on purpose.</p>
<p>The snapshot below uses each calculator’s own default worked example, all at 1 500 ₽ and 1.5 L with a 450 ₽ product cost, and rates last verified {V_HUMAN}. It is not a “which platform is cheaper” ranking: Ozon’s default is a 52% cosmetics commission, Wildberries’ default is a 43.5% T-shirt КВВ, and Yandex Market’s default is a face-care placement example. Change the category and fulfilment on each page before you compare a real SKU.</p>
{table}
<ul>
<li><b>Ozon</b> — commission depends on fulfilment and on a 100 / 300 ₽ price band; FBO and FBS also pay cluster logistics and a 25 ₽ last-mile. realFBS is commission only. Acquiring is not a published public percentage.</li>
<li><b>Wildberries</b> — subject-level КВВ differs for FBW, FBS and DBS. FBW/FBS logistics is a volume tariff times a warehouse coefficient (170% for ordinary WB warehouses since 15 August 2026). DBS is commission only.</li>
<li><b>Yandex Market</b> — placement plus the FBY/FBS/DBS logistics and payment lines in the official tables, including the 42% low-price tariff where it applies. Storage is free in a published window to 31 December 2026; do not assume that lasts.</li>
</ul>
<p>Open the matching calculator to edit category, volume, route or coefficient, and read the limitations on that page — storage, returns and acquiring are often left out of the default total on purpose. Found a tariff we missed? The official file and the verification date are listed under Sources on each calculator.</p>
</div>
</section>
'''


def about_depth_html():
    return f'''
<h2 id="two-dates">The two dates on each calculator</h2>
<p>Each calculator shows a rate-verification date and, separately, a content-updated date. The rate-verification date is {V_HUMAN} for the live tools: that is the last time we checked the official rate cards used in the maths. The content-updated date is when the explanation, examples or limitations on that page last changed. Updating an article does not move the verification date, and we do not back-date explanations to look like a fresh rate check.</p>
<h2 id="what-we-leave-out">What the default totals leave out</h2>
<p>A default result is only as complete as the official fee card we could verify. Advertising, campaign co-funding, penalties, most storage and return-logistics charges, and unpublished contract rates (including acquiring percentages that a platform does not post publicly) are left out unless the page says otherwise or you type them in. Logistics always depends on the route, volume and coefficient stated in the example. If we only have a rate and not a formula, the field is editable and the page says so.</p>
<p>Use one real settlement or payout report as a check before you reprice a catalogue. If a published official rate disagrees with our table, <a href="https://github.com/xhq52465840/tiktok-shop-fee-calculator/issues">open a GitHub issue</a> with the page and the official source.</p>
'''
