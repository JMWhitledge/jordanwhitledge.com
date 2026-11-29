# Red, Blue, and Green: The Conversation I Have Every Election Year

*The Whitledge Brief · Working draft*

Every two years, around election time, I have some version of the same conversation with a client. The other party won. They're going to tank the economy and the stock market. Should we move to cash?

I've heard it from people on both sides and I understand why they ask. If you're a year away from retirement, a bad stretch in the market could reopen decisions you thought were settled: working longer, spending less, or drawing income from a portfolio worth considerably less than it was a few months ago. Those are real concerns.

So I start with the money. When do you expect to retire? How much will you need from the portfolio in the first year? Are you still planning to help your daughter buy a house? A dollar you'll need next spring has a different job from one set aside for a cause twenty years from now. The first has to be there on time, while the second may need decades of growth just to keep its purchasing power. Both can belong in the same portfolio.

## What changes after an election

Elections change our sense of what's likely to happen, and quickly. Researchers studying the 2008 and 2016 elections found that people's expectations for the economy swung sharply along party lines, while the household spending they tracked barely moved. Political news changed what people said about the future far more than how they handled their money.

For some investors, it did change what they did. A study of actual investment accounts after the 2016 election found that the stock share of portfolios in the most Republican fifth of ZIP codes rose by about three-quarters of a percentage point relative to the most Democratic fifth over the following year, after stripping out the effect of rising and falling prices. Most people made little or no change. A small group making large moves drove much of the difference. The effect was strongest among people who watched their accounts closely and made their own decisions.

## What the market has done under both parties

![Four charts showing long-run stock growth by presidential party, losses by president, average returns by White House and congressional control, and the cost of holding stocks under only one party.](red-blue-and-green-charts.svg)

The first chart follows a single investment in U.S. stocks from 1928 through 2025, with the line changing color whenever the party in the White House changed. A hypothetical $100, with dividends reinvested, grew to about $1.16 million before taxes and inflation, with long stretches of growth under both colors.

The second chart shows the hard parts and both colors have them. Year-end figures understate the worst moments. In 2020, the S&P 500 fell about 34% from its February high to its March low, then finished the year up about 18% with dividends. Someone who sold in March could have been right about how bad things were and still struggled to decide when to come back.

The third chart brings Congress into the picture. Some combinations of White House and congressional control have produced higher average returns than others, but the highest average rests on just six calendar years. And every administration takes office in an economy it inherited, with prices that already reflect what investors expect. A bar chart can tell us what happened during those years. It takes more evidence to say why.

## What it costs to sit out

To put a price on the decision, I compared three hypothetical portfolios from 1928 through 2025, shown in the fourth chart. One stayed in stocks the whole time. One moved to Treasury bills whenever a Republican was president and the other moved to bills whenever a Democrat was. Both switching portfolios earned interest while they waited.

Staying invested earned about 10.0% a year. Holding stocks only under Democratic presidents earned about 9.0% and holding them only under Republican presidents earned about 4.4%. That gap between the two partisan rules is real, but I don't think it says much about either party. The investor who held stocks only under Republicans sat in bills through the recoveries that followed the crashes of 1929 and 2008, both of which began under Republican presidents. Economists who have studied the pattern point largely to timing: frightened voters tend to change parties after a crash and frightened markets tend to be priced for better returns ahead. Nobody casting a ballot in 1928 could have known which rule would look smarter a century later. Neither one beat staying put. Across the 69 thirty-year stretches in this period, staying invested beat the better switching rule in 65 and the weaker rule in all 69.

Bills did have their years. In 2022, a fresh $100,000 would have ended the year at about $102,090 in bills and $81,960 in stocks. If you needed that money in December, the difference mattered. If you needed it to support decades of spending, repeatedly stepping out of stocks carried a cost of its own.

A move to cash also leaves you with a second decision. If stocks rise after you sell, what would persuade you to buy them back at a higher price? If they fall, would you buy while the headlines are getting worse? Those questions are worth answering while you still own the stocks.

## What would make me change the portfolio?

Elections can lead to policies that change what we should own. Suppose a change in Medicare reimbursement squeezes a hospital company whose stock makes up a large share of your savings and you also work there. The same policy now puts pressure on your paycheck and your portfolio at once. That's a reason to look at how much of the stock you hold and whether you have enough cash if your income drops. The size of any adjustment should reflect how much you have at risk.

After an election, I ask the same question I'd ask at any other review: what changed about what you own, what you'll need, or when you'll need it?

If you moved up your retirement date, let's make sure the money for those first withdrawals is ready when you need it. If a policy materially changed the risk of an investment you own, let's look at that investment. And if your retirement date, spending needs, and investments are all the same as they were last week, ask what selling would help you do. The money still has the same job it had before Election Day.

---

## Working notes

- Keep `red-blue-and-green-charts.svg` beside this Markdown file so the charts render in Markdown viewers that support local SVGs. The chart file is rebuilt by `build_charts.py`, and its embedded metadata now includes the T-bill series and the three portfolio results.
- Stock data: annual U.S. large-cap total returns from Aswath Damodaran, NYU Stern (histretSP), 1928 through 2025, with historical index data before the modern S&P 500 launched in 1957. Bills: Damodaran's 3-month Treasury bill return series (annual average rate).
- Switching portfolios: $100 start, 1928 through 2025, no taxes, fees, or inflation. The party taking office is coded for the full transition year. Results: stayed invested $1,157,591 (10.02% a year); stocks only under Democrats $457,259 (8.98%); stocks only under Republicans $6,529 (4.36%). Rolling 30-year windows (69 of them, starting 1928 through 1996): staying invested beat the Democrats-only rule in 65 and the Republicans-only rule in all 69. The four exceptions start in 1928, 1929, 1930, and 1987.
- 2022 check: stocks -18.04%, bills 2.09% (Damodaran).
- Loss chart: largest decline from a prior year-end high, measured at year-ends within each presidency, starting from the year-end before the term. It misses intra-year drops (Hoover's true 1929 to 1932 decline was far deeper than the year-end figure). Coolidge's single 1928 year was dropped. Johnson is coded for all of 1963 under the transition-year rule.
- Congress comparison excludes 2001-02, when Senate control changed mid-Congress. Bars resting on fewer than 10 years are shown lighter.
- Meeuwis, Parker, Schoar, and Simester (Journal of Finance, 2022): the authors' late manuscript states "roughly three quarters of 1%" one year after the election, measured with price-constant portfolios (active rebalancing only). Table III, column (2) reports 0.8 under baseline controls. Confirm against the published version before release.
- Mian, Sufi, and Khoshkhou (Review of Economics and Statistics, 2023): partisan shifts in expectations after the 2008 and 2016 elections, no measurable effect on household spending.
- Timing explanation for the party gap: Pástor and Veronesi, "Political Cycles and Stock Returns" (Journal of Political Economy, 2020); Santa-Clara and Valkanov, "The Presidential Puzzle" (Journal of Finance, 2003).
- 2020 decline: S&P 500 price fell about 34% from February 19 to March 23; 2020 total return 18.02% (Damodaran).
- The second-decision questions draw on Ben Carlson, "Don't Mix Your Politics With Your Portfolio" (A Wealth of Common Sense, October 2020). Not quoted; no citation on the site.
