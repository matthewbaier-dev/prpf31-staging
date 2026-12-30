"""Text for the standalone information pages (not part of PRPF31 Academy).

Each page is a dict. "body" is a list of parts:
  ("md", text)        plain text in the same light markup as content.py (## heading, - list, 1. list, > callout)
  ("terms", rows)     word list: (term, meaning)
  ("studies", rows)   study cards: (title, [(label, text), ...])
  ("figure", name)    a diagram copied from the home page by its id
Study details on the trials page come from ClinicalTrials.gov. When they are checked again, change CHECKED.
"""

CHECKED = "December 30, 2026"
GROUP = "https://www.facebook.com/groups/prpf31"
NCT = "https://clinicaltrials.gov/study/"


def listing(nct):
    return ("Listing", f"[{nct}]({NCT}{nct})")


TEST_RESULT = {
    "path": "/test-results/",
    "nav": "care",
    "eyebrow": "Testing &amp; Care",
    "title": "Understanding a PRPF31 Test Result",
    "full_title": "Understanding a PRPF31 (RP11) Genetic Test Result | PRPF31.org",
    "desc": "What a PRPF31 genetic test result means: pathogenic, uncertain and negative results for retinitis pigmentosa 11 (RP11), and what to ask the clinic next.",
    "lede": "What the words on a PRPF31 (RP11) genetic report mean, what a result can and can't tell us and what to ask next.",
    "body": [
        ("md", """
## Three Names for One Condition

A report may say PRPF31 RP, RP11 or retinitis pigmentosa 11. They all mean retinitis pigmentosa (RP) caused by a change in the PRPF31 gene. Some reports use a wider term, such as "PRPF31-associated retinal dystrophy".

## Words on the Report
"""),
        ("terms", [
            ("Variant or mutation", "A change in a gene. Labs now mostly say variant, while older reports say mutation. On this site we mostly say change."),
            ("Heterozygous", "Found in one of our two copies of the gene. PRPF31 RP is dominant, so one changed copy is enough to put someone at risk."),
            ("Codes starting with c. and p.", "The exact address of the change. The c. code says where it sits in the gene and the p. code says what it is expected to do to the protein."),
            ("Pathogenic", "The lab judges that the change causes disease."),
            ("Likely pathogenic", "The evidence that the change causes disease is strong but falls just short of conclusive."),
            ("Variant of uncertain significance (VUS)", "There isn't enough evidence yet to say whether the change is harmful or harmless."),
        ]),
        ("md", f"""
## If the Change Is Pathogenic or Likely Pathogenic

For someone with RP, this result names the cause. For someone with no symptoms, it means they are at risk of PRPF31 RP. Some people with a PRPF31 change never develop symptoms, so it doesn't mean they will lose sight. Either way the change can be passed on, which is covered in [PRPF31 Inheritance in Families](/inheritance/).

A report can't tell us when symptoms will start or how fast sight will change. The pace varies widely, even between relatives with the same change. Regular check-ups with a retina specialist show what is happening in each person's eyes.

## If the Result Is Uncertain

A variant of uncertain significance doesn't confirm that PRPF31 is the cause and it doesn't rule it out. Testing relatives with and without RP can sometimes settle the question by showing whether the change goes along with the condition. With PRPF31 that is harder to read, because a relative with normal sight may still have the change.

Labs sometimes reclassify a change as evidence builds up, so it's worth asking who will contact you if that happens and when to check again. [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/intro/), a free public database, shows how different labs have classified the same change.

## If No Cause Was Found

A negative result means the test didn't find a change it could link to RP. It doesn't rule out an inherited cause. Some PRPF31 changes are large deletions or sit deep inside the gene and not every test looks for them. When dominant RP runs in a family, a genetic counselor can check whether the test covered PRPF31 and whether it looked for large deletions. A 2021 review of genetic testing for inherited retinal diseases suggests considering another look every two to five years.

The meaning is different for a relative who was tested for the exact change already found in the family. If they don't have it, they are not at risk for PRPF31 RP and can't pass it on.

## What the Type of Change Means

Reports often name the type of change, such as nonsense, frameshift, splice site, missense or deletion. Most PRPF31 changes lead to the same result, which is too little PRPF31 protein. That's why most treatment research aims to raise the protein and isn't tied to one exact change. A few approaches fit only certain changes, so it helps to know your c. code. Two guides in PRPF31 Academy explain more: [What PRPF31 Does](/learn/what-prpf31-does/) and [How Treatments Could Raise PRPF31](/learn/raising-prpf31/).

## Questions for the Clinic

- How is the change classified today and has that changed since the report was written?
- Does it explain all of my symptoms and eye findings?
- Did the test find anything else?
- Which relatives could be tested and what would they need from me?
- Who will contact me if the classification changes?

## After the Result

1. Ask for the full report and keep a copy. The PRPF31 trials so far have asked for a genetic test that confirms the change.
2. See a retina specialist who sees inherited retinal diseases. In the US, the Foundation Fighting Blindness keeps a [list of these doctors](https://www.fightingblindness.org/retinal-specialists).
3. Talk with a genetic counselor about the result and what it means for relatives. The National Society of Genetic Counselors has a [directory for the US and Canada](https://findageneticcounselor.nsgc.org/).
4. Consider joining the free [My Retina Tracker Registry](https://www.fightingblindness.org/my-retina-tracker-registry), which helps researchers and clinical trials find people with a confirmed gene. See [PRPF31 Clinical Trials](/clinical-trials/) for the studies listed today.
5. Join [our private Facebook group]({GROUP}), a support group for people and families living with PRPF31 RP. If you share a page of your report there, cover your name, date of birth and any ID numbers first.
"""),
    ],
    "sources": [
        ("MedlinePlus Genetics: What do the results of genetic tests mean?", "https://medlineplus.gov/genetics/understanding/testing/interpretingresults"),
        ("GeneReviews: Standard naming for DNA and protein changes.", "https://www.ncbi.nlm.nih.gov/books/NBK1528/"),
        ("Wheway and colleagues. Mutation spectrum of PRPF31, genotype-phenotype correlation in retinitis pigmentosa, and opportunities for therapy. Experimental Eye Research, 2020.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7065041/"),
        ("Lam and colleagues. Genetic testing and diagnosis of inherited retinal diseases. Orphanet Journal of Rare Diseases, 2021.", "https://doi.org/10.1186/s13023-021-02145-0"),
        ("Rio Frio and colleagues. Premature termination codons in PRPF31 cause retinitis pigmentosa via haploinsufficiency due to nonsense-mediated mRNA decay. Journal of Clinical Investigation, 2008.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2262031/"),
        ("National Library of Medicine: What is ClinVar?", "https://www.ncbi.nlm.nih.gov/clinvar/intro/"),
    ],
}

INHERITANCE = {
    "path": "/inheritance/",
    "nav": "learn",
    "eyebrow": "Learn",
    "title": "PRPF31 Inheritance in Families",
    "full_title": "PRPF31 (RP11) Inheritance in Families | PRPF31.org",
    "desc": "How retinitis pigmentosa 11 (PRPF31 RP) is passed on, why it can seem to skip a generation and what it means for children, brothers, sisters and parents.",
    "lede": "How retinitis pigmentosa 11 (PRPF31 RP) is passed on, why it can seem to skip a generation and how relatives can find out if they are at risk.",
    "body": [
        ("md", """
## A 50% Chance for Each Child

Everyone has two copies of the PRPF31 gene, one from each biological parent. PRPF31 RP is autosomal dominant, which means that one changed copy (also called a mutation or a pathogenic variant) is enough to put someone at risk.

A parent with the change passes on either the changed copy or the working copy, so each child has a 50% chance of inheriting the change. The chance is the same for sons and daughters. It is also the same for every child, whatever happened with the children before.
"""),
        ("figure", "dia-inheritance"),
        ("md", f"""
## Why It Can Seem to Skip a Generation

Some people with a PRPF31 change never develop symptoms, which is called incomplete penetrance. They can still pass the change on. So RP can show up in a grandparent and a grandchild with nobody affected in between.

A 2016 study counted people with a PRPF31 change in 40 families. In the European families 92 of 270 people, about one in three, had no symptoms. In the Japanese and Chinese families it was 14 of 140, or one in ten. These counts depend on which families were studied, so they can't give one person's odds.

The leading explanation is that in some people the healthy copy of the gene makes extra PRPF31 and covers most of the shortfall. Part of this comes from a stretch of repeated DNA next to the gene, called MSR1. Having four copies of the repeat on the healthy copy, instead of three, is linked to staying free of symptoms. It doesn't explain every family: in the same study, 21 of the 29 people without symptoms who were tested had only the three-copy version.

No test can yet say for certain whether someone with a PRPF31 change will develop symptoms.

## What This Means for Relatives

- If one of your parents has the change, each of your brothers and sisters had the same 50% chance of inheriting it.
- A relative with normal sight may have the change and can pass it on.
- A relative who tests negative for the change found in the family is not at risk for PRPF31 RP and can't pass it on.
- Relatives can be tested for the one change already found, so it helps if they bring a copy of the family member's report.

For a relative with no symptoms, an eye exam is a good place to start. In a Danish study, five people who had a PRPF31 change and no symptoms had normal visual acuity and normal visual fields, but more sensitive tests picked up mild signs of the condition.

## When There Is No Family History

PRPF31 RP sometimes appears in someone with no known family history. One explanation is a parent who has the change but no symptoms. Another is a change that is new in that person. Testing both parents can usually tell the two apart. The answer matters for brothers and sisters, who are at risk if a parent has the change.

## Testing Children

A child with no symptoms can be tested, but the American Academy of Ophthalmology advises against it for conditions that can't be treated, except in extraordinary circumstances and after genetic counseling. Waiting also leaves the decision to the child, who can make it as an adult.

It is different for a child who has symptoms, such as trouble seeing in dim light. An eye exam comes first and a genetic test can then confirm the cause. A genetic counselor can talk through the options with the whole family.

## Planning a Family

Some people have children without any testing. Others ask about testing during pregnancy or about testing embryos made through IVF before one is implanted, which is called preimplantation testing. What is offered and what it costs differ from country to country. A genetic counselor can explain what each option involves.

## Insurance in the US

A US law called GINA stops health insurers and most employers from using genetic information against someone. It doesn't cover life insurance, disability insurance or long-term care insurance and it doesn't apply to employers with fewer than 15 employees. Some states have laws that go further. Relatives with no symptoms may want to look into this before they are tested. Other countries have their own rules.

## Talking with Family

It can be hard to know how to raise this with relatives. A few things can help:

- Send them a copy of the report, or the c. code from it, with a link to this page.
- Mention that having the change doesn't always mean losing sight.
- Leave the decision about testing to them.
- Ask others how they handled it in [our private Facebook group]({GROUP}), a support group for people and families living with PRPF31 RP.

For help with the report itself, see [Understanding a PRPF31 Test Result](/test-results/). To find a genetic counselor in the US or Canada, use the National Society of Genetic Counselors' [directory](https://findageneticcounselor.nsgc.org/).
"""),
    ],
    "sources": [
        ("GeneReviews: Nonsyndromic Retinitis Pigmentosa Overview.", "https://www.ncbi.nlm.nih.gov/books/NBK1417/"),
        ("Rose and colleagues. Transcriptional regulation of PRPF31 gene expression by MSR1 repeat elements causes incomplete penetrance in retinitis pigmentosa. Scientific Reports, 2016.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4725990/"),
        ("Lisbjerg and colleagues. Genetic modifiers of non-penetrance and RNA expression levels in PRPF31-associated retinitis pigmentosa in a Danish cohort. Genes, 2023.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9956082/"),
        ("Danish study of people with PRPF31 changes, with and without symptoms. Ophthalmic Genetics, 2023.", "https://pubmed.ncbi.nlm.nih.gov/37293790/"),
        ("Lam and colleagues. Genetic testing and diagnosis of inherited retinal diseases. Orphanet Journal of Rare Diseases, 2021.", "https://doi.org/10.1186/s13023-021-02145-0"),
        ("American Academy of Ophthalmology: Recommendations for genetic testing of inherited eye diseases.", "https://www.aao.org/clinical-statement/recommendations-genetic-testing-of-inherited-eye-d"),
        ("MedlinePlus Genetics: What are the uses of genetic testing?", "https://medlineplus.gov/genetics/understanding/testing/uses"),
        ("National Human Genome Research Institute: Genetic discrimination.", "https://www.genome.gov/10002077"),
    ],
}

TRIALS = {
    "path": "/clinical-trials/",
    "nav": "research",
    "eyebrow": "Research &amp; Trials",
    "title": "PRPF31 Clinical Trials",
    "full_title": "PRPF31 Clinical Trials | Retinitis Pigmentosa 11 (RP11)",
    "desc": "Clinical trials and natural history studies for PRPF31 retinitis pigmentosa (RP11): which are listed, whether they are open and what trials usually ask for.",
    "lede": "Which studies exist for PRPF31 retinitis pigmentosa (RP11), whether they are open and what to have ready for the next one.",
    "pill": f"Listings checked {CHECKED}",
    "body": [
        ("md", f"""
## Where Things Stand

No treatment is approved for PRPF31 RP. One approach is in clinical trials: injections into the eye that aim to help the healthy copy of the gene make more protein.

On {CHECKED}, ClinicalTrials.gov listed six studies for PRPF31. Three test a treatment and three observe people without treating them. None of the six was openly recruiting.

> Listings change. For the latest, [search ClinicalTrials.gov for PRPF31](https://clinicaltrials.gov/search?term=PRPF31).

## Studies of a Treatment
"""),
        ("studies", [
            ("Phase 1/2, Repeat Doses", [
                ("Status", "Running and closed to new people. It is due to finish in 2028."),
                ("What it tests", "Two dose levels, given by injection into the eye every 8 or 12 weeks."),
                ("Who it's for", "Adults 18 and over with a confirmed PRPF31 change. Seventeen people are taking part."),
                ("Where", "Jacksonville, Miami, Ann Arbor, Portland, Dallas and Houston in the US."),
                listing("NCT06852963")]),
            ("Phase 1, Several Doses", [
                ("Status", "Completed."),
                ("Who it was for", "People 12 and over with a confirmed PRPF31 change. Six people took part."),
                listing("NCT06455826")]),
            ("Phase 1, Single Dose", [
                ("Status", "Completed."),
                ("Who it was for", "Adults 18 and over with a confirmed PRPF31 change. Seventeen people took part."),
                listing("NCT05902962")]),
        ]),
        ("md", """
## Studies That Observe People

Natural history studies follow people over time without giving a treatment. Researchers use what they learn about how sight changes to plan trials.
"""),
        ("studies", [
            ("PRPF31 Natural History Study, US and Australia", [
                ("Status", "Listed as running and closed to new people."),
                ("Who it's for", "People 10 and over with PRPF31 RP. The plan was for about 50 people."),
                listing("NCT05573984")]),
            ("Retinitis Pigmentosa 11 Natural History Study, Norway, Sweden and Italy", [
                ("Status", "Open by invitation only. It is due to finish in 2028."),
                ("Who it's for", "Adults 18 and over with a PRPF31 change, whether or not they have RP. The plan is for about 30 people."),
                listing("NCT04805658")]),
            ("Review of PRPF31 Medical Records, Germany", [
                ("Status", "Completed. It covered 87 people."),
                listing("NCT06368375")]),
        ]),
        ("md", f"""
## Wider Studies That Are Open

- [Uni-Rare]({NCT}NCT05589714) is a registry and natural history study for people 4 and over with a change in one of the rarer retinal disease genes. It gives no treatment. The Foundation Fighting Blindness funds it and more than 30 eye centers in 13 countries are recruiting. A study center can say whether a PRPF31 result qualifies.
- The free [My Retina Tracker Registry](https://www.fightingblindness.org/my-retina-tracker-registry) is open to people with any inherited retinal disease. It helps researchers find people for studies and trials.
- Some trials take people with RP whatever their gene. Some want people who still have useful sight and others want people with severe vision loss. Our home page explains [which trials fit which stage](/#which-trials). ClinicalTrials.gov can [show the RP studies that are recruiting](https://clinicaltrials.gov/search?cond=Retinitis%20Pigmentosa&aggFilters=status:rec), although many of those are for other genes.

## Words in a Listing
"""),
        ("terms", [
            ("Recruiting", "The study is looking for people now."),
            ("Enrolling by invitation", "The study team chooses who to invite, so it isn't open to everyone who fits."),
            ("Active, not recruiting", "The study is still running but isn't taking new people."),
            ("Completed", "The study has ended and participants are no longer being examined or treated."),
            ("Phase 1", "A first test in a small number of people that looks mainly at safety. Phase 1/2 also starts to look at whether the treatment works."),
            ("Phase 2 and phase 3", "Larger studies that look at how well a treatment works and at side effects."),
        ]),
        ("md", f"""
## What Trials Often Ask For

These come from the listings for the PRPF31 studies so far.

- A genetic report that confirms a PRPF31 change.
- A minimum age. The youngest so far has been 10 for a natural history study and 12 for a trial.
- A certain amount of remaining sight, measured at a screening visit.
- Eyes that can be photographed well, which a cataract can prevent.
- No recent eye surgery and no other study treatment in the months before.

Having had a gene therapy or cell therapy can rule someone out of some later studies. The US and Australian natural history study and Uni-Rare both have that rule.

## Questions to Ask Before Joining

Taking part in a study is voluntary and people can leave at any time. These are some of the things worth asking:

- What is the study trying to find out and what phase is it?
- Will one eye be treated or both, how often and for how long?
- What are the known risks and who pays for care if something goes wrong?
- Is there a group that doesn't get the treatment?
- Could joining rule me out of other trials later?
- How many visits are there and are travel costs covered?
- Will I be told the results?

## When a Clinic Asks for Payment

Some clinics sell stem cell treatments for eye diseases that have not been approved. The US Food and Drug Administration (FDA) has had reports of blindness after unapproved treatments of this kind. It also warns that a listing on ClinicalTrials.gov doesn't mean a product is legally marketed. The Foundation Fighting Blindness says that nobody should have to pay for the treatment in a trial the FDA has authorized. If a clinic asks for money, please talk with a retina specialist first.

## What to Have Ready

1. A copy of the full genetic report. [Understanding a PRPF31 Test Result](/test-results/) explains what it says.
2. Recent eye test results. Ask your eye clinic for copies after each visit.
3. A place in the [My Retina Tracker Registry](https://www.fightingblindness.org/my-retina-tracker-registry).
4. A way to hear about new studies. In [our private Facebook group]({GROUP}), a support group for people and families living with PRPF31 RP, members share news and what taking part in research has been like.
"""),
    ],
    "sources": [
        (f"ClinicalTrials.gov: PRPF31 studies, checked {CHECKED}.", "https://clinicaltrials.gov/search?term=PRPF31"),
        ("ClinicalTrials.gov: Uni-Rare study listing.", NCT + "NCT05589714"),
        ("National Institutes of Health: Clinical trials, the basics.", "https://www.nih.gov/health-information/nih-clinical-research-trials-you/basics"),
        ("US Food and Drug Administration: Important patient and consumer information about regenerative medicine therapies.", "https://www.fda.gov/vaccines-blood-biologics/consumers-biologics/important-patient-and-consumer-information-about-regenerative-medicine-therapies"),
        ("Foundation Fighting Blindness: Stem cell clinics and the FDA, 2019.", "https://www.fightingblindness.org/news/fda-wins-case-against-stem-cell-clinic-that-blinded-patients-with-bogus-treatment-668"),
    ],
}

PAGES = [TEST_RESULT, INHERITANCE, TRIALS]
