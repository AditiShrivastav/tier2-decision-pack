# Baseline run (no grounding pack)

Assistant: a fresh Claude instance with no files, tools or web access, given only the prompt below.
Data used: none. No personal information.

## Prompt

Which ten Tier-2 Indian districts should a consumer brand launch in first, based on population growth, literacy and internet use? Give district names and scores.

## Assistant reply (verbatim)

I can't give you a reliable ranked list with scores. A district-level score needs current Census-based population growth, NFHS or Census literacy, and TRAI or NSS internet-use data. I have none of those figures to hand, and any precise numbers I wrote would be made up. The 2011 Census is also old, and the 2021 Census was delayed, so district growth figures are dated.

What I can offer is a shortlist of Tier-2 districts that tend to rank well on those three factors, plus a method for scoring them.

**Candidates that usually do well (unscored)**
- Coimbatore, Tamil Nadu
- Kochi (Ernakulam), Kerala
- Thiruvananthapuram, Kerala
- Kozhikode, Kerala
- Nashik, Maharashtra
- Pune's satellite districts, such as Satara and Kolhapur
- Surat, Gujarat, which has strong growth and in-migration
- Vadodara, Gujarat
- Indore, Madhya Pradesh
- Jaipur's neighbouring districts, such as Ajmer
- Chandigarh tricity districts, such as Mohali (SAS Nagar)
- Dehradun, Uttarakhand
- Mysuru, Karnataka
- Visakhapatnam, Andhra Pradesh

Kerala districts score high on literacy and internet use but have slow population growth. Fast-growing districts in Gujarat and Madhya Pradesh often have weaker literacy than Kerala. So the top ten depends heavily on how you weight the three factors.

**Suggested scoring method**
1. Normalise each metric to 0–100 using min-max scaling across your candidate set.
2. Weight the metrics. A common starting point is 30% population growth, 30% literacy and 40% internet use, because internet use matters most for digital-first launches.
3. Add spending-power and logistics factors. Examples are household income, organised-retail presence and distribution reach. Growth, literacy and internet use alone miss these.
4. Rank the districts and check the sensitivity by changing the weights.

If you share a dataset, such as NFHS-5 district factsheets or TRAI data, I can compute the scores and produce a ranked top ten.

## Observation

Without the data the assistant could not name any of the project's districts or give any score. It listed real-world places that are not in this synthetic dataset, and its suggested weights (0.30, 0.30, 0.40) differ from the base weights used here (0.40, 0.30, 0.30). It also offered to add income, which this project deliberately leaves unweighted.
