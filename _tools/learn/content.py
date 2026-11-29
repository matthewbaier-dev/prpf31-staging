# Content for PRPF31 Academy, the PRPF31.org course.
# Mini markup in guide bodies: "## " heading, "- " bullet, "1. " numbered item,
# "> " callout note, [text](url) link, **bold**. Blank line between blocks.

TITLE = "PRPF31 Academy"
FULL_TITLE = "PRPF31 Academy: A Free Step-by-Step Course on PRPF31 Retinitis Pigmentosa (RP11)"
SHORT = "PRPF31 Academy"
EYEBROW = "Free Online Course"

HUB = {
    "lede": "A step-by-step course on PRPF31 retinitis pigmentosa (RP11), from the basics of biology to the treatments being developed. Go at your own pace.",
    "intro": [
        "Most of us came away from our diagnosis with a genetic report full of words we'd never heard before. This course is for anyone with PRPF31 (RP11) and for the people who support them: partners, parents, grown children and friends. You don't need any science background.",
        "It takes about 8 hours in all, spread over as many days or weeks as you like. By the last chapter you'll be able to follow a conversation with your retina specialist, genetic counselor or a researcher and know which questions to ask.",
    ],
    "how": [
        ("Five Chapters, in Order", "Each chapter builds on the one before. The steps are numbered from 1 to 22, so you always know what comes next."),
        ("Free Sources and Our Own Guides", "Most steps are free videos, readings and interactive pages from places like the National Eye Institute, MedlinePlus and Cold Spring Harbor Laboratory. Where we couldn't find a good plain explanation, we wrote a short guide ourselves."),
        ("Track Your Progress", "Tick off each step as you finish it. Your progress is saved only in this browser (we don't collect it)."),
    ],
    "note": "This course is for general learning and isn't medical advice. Your retina specialist and genetic counselor know your situation and are the right people to ask about your own eyes, results and family. Where we link to other websites, we chose each one because it explains something well. We don't endorse any company, treatment or trial.",
}

# Step types: video, reading, interactive, audio, course, paper, guide
STAGES = [
    {
        "n": 1,
        "slug": "chapter-1",
        "title": "Get Oriented",
        "time": "About 25 minutes",
        "summary": "What RP is, what the retina does and where PRPF31 fits in.",
        "outcome": "By the end of this chapter you'll know what retinitis pigmentosa is, what the retina does and where PRPF31 (RP11) fits in.",
        "why": "These three steps cover what RP is and how the retina works. The rest of the course builds on them.",
        "steps": [
            {"n": 1, "type": "guide", "title": "Start Here", "source": "PRPF31.org", "time": "5 min",
             "url": "/learn/start-here/", "why": "A one-page summary of PRPF31 (RP11), where the science stands and how this course works."},
            {"n": 2, "type": "reading", "title": "Retinitis Pigmentosa", "source": "National Eye Institute", "time": "10 min",
             "url": "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/retinitis-pigmentosa",
             "why": "The US National Eye Institute's overview of RP, covering symptoms, causes, diagnosis and current research."},
            {"n": 3, "type": "video", "title": "Vision: Crash Course Anatomy & Physiology #18", "source": "CrashCourse", "time": "10 min",
             "url": "https://www.youtube.com/watch?v=o0DYP-u1rNM",
             "why": "How the eye focuses light onto the retina, how the retina's layers are arranged and how rods and cones turn light into signals for the brain.",
             "note": "It moves quickly, so pause as often as you like. MedlinePlus has a slower one-minute [retina animation](https://medlineplus.gov/ency/anatomyvideos/000106.htm) with an audio-described version."},
        ],
        "optional": [
            {"type": "reading", "title": "Fascinating Facts About Retinal Cells", "source": "Foundation Fighting Blindness", "time": "10 min",
             "url": "https://www.fightingblindness.org/research/fascinating-facts-about-retinal-cells-3896",
             "why": "A tour of the retina's layers, from the blood supply and the RPE to the rods, cones and the cells that carry signals to the brain, with notes on which layers matter in different diseases and treatments."},
        ],
        "terms": [
            ("Retina", "The thin layer of tissue lining the back of the eye. It turns light into signals that travel to the brain."),
            ("Rods", "Light-sensing cells that work in dim light and cover most of our side vision."),
            ("Cones", "Light-sensing cells that work in bright light and give us sharp central vision and color."),
            ("RPE", "The retinal pigment epithelium: a single layer of cells beneath the rods and cones that supports and feeds them."),
            ("Retinitis pigmentosa (RP)", "A group of inherited conditions in which the retina's light-sensing cells slowly lose function."),
            ("Inherited retinal disease (IRD)", "The umbrella term for eye conditions caused by gene changes that affect the retina. RP is one of them."),
        ],
        "checks": [
            ("Which light-sensing cells are usually affected first in RP and what does that mean day to day?",
             "The rods. They handle dim light and side vision, so trouble seeing at night or in dim rooms is usually the first sign."),
            ("What does the RPE do?",
             "It is the support layer under the rods and cones. It feeds them and clears away the worn tips they shed every day."),
            ("Is RP11 a different condition from PRPF31 RP?",
             "No. RP11 is the older name for RP caused by changes in the PRPF31 gene."),
        ],
    },
    {
        "n": 2,
        "slug": "chapter-2",
        "title": "Biology Basics",
        "time": "About 45 minutes",
        "summary": "Genes, inheritance and splicing: the biology behind PRPF31.",
        "outcome": "By the end of this chapter you'll understand what genes are, how they are inherited and how a cell edits a gene's message before using it, a step called splicing that comes up throughout the rest of the course.",
        "why": "PRPF31 (RP11) is part of the machinery that does this editing, so the rest of the course is much easier to follow once splicing makes sense.",
        "steps": [
            {"n": 4, "type": "video", "title": "DNA, Chromosomes, Genes, and Traits: An Intro to Heredity", "source": "Amoeba Sisters", "time": "8 min",
             "url": "https://www.youtube.com/watch?v=8m6hHRlKwxY",
             "why": "A cartoon video on how DNA, chromosomes and genes relate to each other.",
             "note": "If you'd rather read than watch, Learn.Genetics covers the same basics on its page [What Are DNA and Genes?](https://learn.genetics.utah.edu/content/basics/dna)."},
            {"n": 5, "type": "reading", "title": "What Are Dominant and Recessive?", "source": "Learn.Genetics, University of Utah", "time": "15 min",
             "url": "https://learn.genetics.utah.edu/content/basics/patterns",
             "why": "Why we each have two copies of every gene and what makes a trait dominant."},
            {"n": 6, "type": "reading", "title": "What Are the Different Ways a Genetic Condition Can Be Inherited?", "source": "MedlinePlus", "time": "10 min",
             "url": "https://medlineplus.gov/genetics/understanding/inheritance/inheritancepatterns/",
             "why": "Explains autosomal dominant inheritance, the pattern PRPF31 follows, alongside the other ways conditions are passed on.",
             "note": "For the 50% chance for each child, see MedlinePlus's [page on family risk](https://medlineplus.gov/genetics/understanding/inheritance/riskassessment)."},
            {"n": 7, "type": "video", "title": "Transcription and Translation: The Central Dogma of Biology", "source": "Cold Spring Harbor Laboratory DNA Learning Center", "time": "3 min",
             "url": "https://dnalc.cshl.edu/resources/3d/central-dogma.html",
             "why": "A 3D animation of how a cell copies a gene into a working copy called RNA, edits it and then reads it to build a protein.",
             "note": "The editing step in the middle is called splicing. PRPF31 is part of the machine that does it, so that part is worth watching twice. A full transcript is on the page."},
            {"n": 8, "type": "video", "title": "An Introduction to RNA Splicing", "source": "Cold Spring Harbor Laboratory DNA Learning Center", "time": "3 min",
             "url": "https://dnalc.cshl.edu/view/16936-An-Introduction-to-RNA-Splicing.html",
             "why": "Rich Roberts, who shared the 1993 Nobel Prize for discovering that genes come in pieces, explains splicing by comparing it to editing a film. He also covers how one gene can make more than one protein, and how changing a single cut point changes what gets made. That idea comes back in Chapter 4.",
             "note": "A full transcript is on the page."},
            {"n": 9, "type": "guide", "title": "Faulty Messages and Why Amounts Matter", "source": "PRPF31.org", "time": "5 min",
             "url": "/learn/messages-and-amounts/",
             "why": "How cells deal with faulty messages and why having too little of a protein can cause disease."},
        ],
        "optional": [
            {"type": "interactive", "title": "Transcribe and Translate a Gene", "source": "Learn.Genetics, University of Utah", "time": "15 min",
             "url": "https://learn.genetics.utah.edu/content/basics/txtl",
             "why": "An interactive page where you copy a gene and build a protein yourself, one step at a time.",
             "note": "It covers the same ground as step 7 but depends on seeing small details on screen."},
            {"type": "video", "title": "RNA Splicing, Step by Step", "source": "Cold Spring Harbor Laboratory DNA Learning Center", "time": "5 min",
             "url": "https://dnalc.cshl.edu/view/16939-RNA-Splicing.html",
             "why": "A step-by-step animation of how the splicing machine removes an intron, with each step explained in short text on screen. It goes into more detail than steps 7 and 8.",
             "note": "There's no narration, and it depends on seeing small details on screen."},
            {"type": "course", "title": "Introduction to Genetics and Evolution", "source": "Duke University on Coursera", "time": "About 25 hours",
             "url": "https://www.coursera.org/learn/genetics-evolution",
             "why": "A university course for anyone who wants to go much further. Check the course page for free options; the certificate costs money."},
        ],
        "terms": [
            ("DNA", "The molecule that carries our genetic instructions, written in four chemical letters."),
            ("Gene", "A stretch of DNA that holds the recipe for one product, usually a protein."),
            ("Chromosome", "A tightly packed bundle of DNA. Most of our cells have 23 pairs."),
            ("Allele", "One version of a gene. We each have two, one from each parent."),
            ("Dominant", "A pattern in which one changed copy of a gene is enough to cause a condition."),
            ("RNA", "A working copy of a gene that the cell reads to build a protein."),
            ("Protein", "A molecule built from a gene's recipe. Proteins do most of the work in our cells."),
            ("Exon and intron", "The parts of a gene's message that are kept (exons) and cut out (introns)."),
            ("Splicing", "The editing step that cuts the introns out of a gene's message and joins the exons."),
            ("Spliceosome", "The cell's editing machine for splicing. PRPF31 is one of its parts."),
            ("Nonsense-mediated decay", "A quality check in which the cell destroys messages that have a stop signal too early."),
        ],
        "checks": [
            ("If a parent has a PRPF31 change, what is the chance that each child inherits it?",
             "50% for each child, sons and daughters alike. Inheriting the change doesn't always mean developing symptoms. Chapter 3 explains why."),
            ("In splicing, which parts of the message are kept?",
             "The exons. The introns are cut out and the exons are joined."),
            ("What usually happens to a message that has a stop signal too early?",
             "The cell destroys it before much protein is made. This check is called nonsense-mediated decay."),
        ],
    },
    {
        "n": 3,
        "slug": "chapter-3",
        "title": "PRPF31 and Your Diagnosis",
        "time": "About 35 minutes",
        "summary": "What PRPF31 does, why the retina is affected and how to read test results.",
        "outcome": "By the end of this chapter you'll know what PRPF31 (RP11) does, why it mostly affects the retina, how to read a genetic test report and what each common eye test measures.",
        "why": "Here the biology from Chapter 2 is applied to PRPF31 itself. This chapter also covers genetic test reports and eye tests, which come up at most appointments.",
        "steps": [
            {"n": 10, "type": "guide", "title": "What PRPF31 Does", "source": "PRPF31.org", "time": "10 min",
             "url": "/learn/what-prpf31-does/",
             "why": "PRPF31's job in the cell, why half isn't enough, why some people with a change keep their sight and why the type of change can matter."},
            {"n": 11, "type": "guide", "title": "Why Mostly the Retina", "source": "PRPF31.org", "time": "5 min",
             "url": "/learn/why-the-retina/",
             "why": "PRPF31 is needed in every cell, yet the disease shows up mainly in the retina. This guide covers the main explanations researchers have put forward."},
            {"n": 12, "type": "reading", "title": "What Do the Results of Genetic Tests Mean?", "source": "MedlinePlus", "time": "10 min",
             "url": "https://medlineplus.gov/genetics/understanding/testing/interpretingresults/",
             "why": "Explains positive, negative and uncertain results, including a variant of uncertain significance (VUS)."},
            {"n": 13, "type": "guide", "title": "Eye Tests Explained", "source": "PRPF31.org", "time": "10 min",
             "url": "/learn/eye-tests/",
             "why": "What each common eye test shows, what it's like to take and why researchers care about it."},
        ],
        "optional": [
            {"type": "reading", "title": "What Is ClinVar?", "source": "National Library of Medicine", "time": "10 min",
             "url": "https://www.ncbi.nlm.nih.gov/clinvar/intro/",
             "why": "ClinVar is the free public database where labs share how they classify gene changes. This page explains what it holds and how labs update their classifications.",
             "note": "Written for professionals. Skim it for the main idea."},
            {"type": "reading", "title": "Nonsyndromic Retinitis Pigmentosa Overview", "source": "GeneReviews", "time": "1 hour or more",
             "url": "https://www.ncbi.nlm.nih.gov/books/NBK1417/",
             "why": "The detailed medical reference on RP genes, diagnosis and care, written for clinicians."},
            {"type": "video", "title": "Movies of Splicing", "source": "MRC Laboratory of Molecular Biology, Cambridge", "time": "15 min",
             "url": "https://www2.mrc-lmb.cam.ac.uk/groups/nagai/movies-of-splicing",
             "why": "Animations of the editing machine from one of the labs that worked out its 3D structure.",
             "note": "Technical and very visual."},
        ],
        "terms": [
            ("Haploinsufficiency", "When one working copy of a gene can't make enough of its product. With PRPF31, it means too little of the protein."),
            ("Incomplete penetrance", "When some people with a gene change never develop symptoms."),
            ("Variable expressivity", "When the same gene change causes milder symptoms in one person and more severe symptoms in another, even within a family."),
            ("Variant", "A difference in a gene's DNA. Test reports often use this word for a change."),
            ("Mutation", "An older word for a gene change. Many reports and doctors still use it."),
            ("Pathogenic variant", "A gene change judged to cause disease. A likely pathogenic variant has strong evidence that falls just short of conclusive."),
            ("Variant of uncertain significance (VUS)", "A gene change that can't yet be classified as harmful or harmless."),
            ("ClinVar", "A free public database where labs share how they classify gene changes."),
            ("Genetic counselor", "A health professional trained to explain genetic test results and what they mean for a family."),
            ("ERG", "Electroretinogram: a test that records the retina's electrical response to flashes of light."),
            ("OCT", "Optical coherence tomography: a scan that uses light to make a cross-section picture of the retina."),
        ],
        "checks": [
            ("What do most PRPF31 changes lead to in the cell?",
             "Too little PRPF31 protein. The changed copy makes little or no working protein. The healthy copy alone can't make enough for the retina."),
            ("A relative has the same PRPF31 change but normal sight. How is that possible?",
             "Incomplete penetrance. In some people the healthy copy makes more protein, enough to make up most of the shortfall. Symptoms can also start later in life, so an eye exam is still worthwhile."),
            ("Your report lists a VUS. What does that mean?",
             "The lab found a change but can't yet say whether it causes disease. It can be reclassified as evidence builds, so ask your genetic counselor how you'll hear about it."),
        ],
    },
    {
        "n": 4,
        "slug": "chapter-4",
        "title": "How Treatments Could Work",
        "time": "About 1 hour",
        "summary": "The main approaches in development, explained by type.",
        "outcome": "By the end of this chapter you'll understand the main kinds of treatment being developed for PRPF31 (RP11) and for RP in general and why the amount of PRPF31 matters.",
        "why": "There is no approved treatment for PRPF31 RP yet. Knowing how each approach works makes news stories and trial descriptions easier to follow. We describe approaches by type and don't endorse any company, treatment or trial.",
        "steps": [
            {"n": 14, "type": "reading", "title": "What Is Gene Therapy?", "source": "American Society of Gene and Cell Therapy", "time": "10 min",
             "url": "https://patienteducation.asgct.org/understanding-cell-gene-therapy/what-is-gene-therapy",
             "why": "An introduction for patients from the main professional society for gene therapy."},
            {"n": 15, "type": "video", "title": "Fixing Genes with ASOs", "source": "Harvard Medical School", "time": "5 min",
             "url": "https://hms.harvard.edu/news-events/multimedia/fixing-genes-asos",
             "why": "An animated overview of antisense oligonucleotides (ASOs), short made-to-order strands of genetic material, and how they're used to treat some genetic conditions.",
             "note": "The page also links to an audio-described version."},
            {"n": 16, "type": "guide", "title": "How Treatments Could Raise PRPF31", "source": "PRPF31.org", "time": "10 min",
             "url": "/learn/raising-prpf31/",
             "why": "The main approaches for PRPF31 RP and for RP in general, by type. It also covers why researchers are careful not to raise PRPF31 too far."},
            {"n": 17, "type": "audio", "title": "Eye on the Cure, Episode 97: Lindsey Rambo", "source": "Foundation Fighting Blindness", "time": "39 min",
             "url": "https://www.fightingblindness.org/podcasts/eye-on-the-cure-podcast-episode-97-lindsey-rambo-925",
             "why": "The first person treated in a gene therapy trial for another inherited retinal disease talks about the experience in her own words.",
             "note": "There's no transcript for this episode yet. Transcripts of many other episodes are on the [podcast transcript page](https://www.fightingblindness.org/news/eye-cure-podcast-transcripts-377)."},
        ],
        "optional": [
            {"type": "video", "title": "Antisense Oligonucleotide Therapy for SMA", "source": "Cold Spring Harbor Laboratory DNA Learning Center", "time": "5 min",
             "url": "https://dnalc.cshl.edu/view/16950-2D-Animation-of-Antisense-Oligonucleotide-Therapy-for-SMA.html",
             "why": "An animation of how an ASO changes the way a gene is spliced, using spinal muscular atrophy (SMA), a different disease, as its example. In SMA the ASO helps a backup gene make more working protein, a similar goal to turning up the healthy copy of PRPF31.",
             "note": "No narration or transcript."},
            {"type": "reading", "title": "Viral Vectors", "source": "American Society of Gene and Cell Therapy", "time": "10 min",
             "url": "https://patienteducation.asgct.org/vector-delivery/viral-vectors",
             "why": "How modified viruses are used to deliver a gene into cells, including AAV (adeno-associated virus), the type most often used in the eye."},
            {"type": "reading", "title": "What Is Genome Editing?", "source": "National Human Genome Research Institute", "time": "10 min",
             "url": "https://www.genome.gov/about-genomics/policy-issues/what-is-Genome-Editing",
             "why": "How gene editing tools such as CRISPR cut DNA at a chosen spot, with a short look at the questions that remain."},
        ],
        "terms": [
            ("Gene therapy", "A treatment that adds, replaces or changes genetic material in cells."),
            ("Vector", "The delivery vehicle, often a modified virus, that takes a gene into cells."),
            ("AAV", "Adeno-associated virus: a modified virus that is the most common delivery vehicle for eye gene therapy."),
            ("Subretinal injection", "An injection under the retina, given during eye surgery."),
            ("Intravitreal injection", "An injection into the clear gel that fills the eye."),
            ("Antisense oligonucleotide (ASO)", "A short, made-to-order strand of genetic material that changes how a gene's message is handled."),
            ("Gene editing", "Changing DNA directly, for example with CRISPR."),
            ("Gene-agnostic", "Describes a treatment that works regardless of which gene causes the condition."),
            ("Optogenetics", "A gene-agnostic approach that makes surviving cells in the retina sensitive to light."),
        ],
        "checks": [
            ("Why could one treatment help most people with PRPF31 RP?",
             "Most PRPF31 changes end the same way, with too little protein. A treatment that raises the amount doesn't depend on the exact change."),
            ("Why aim for a healthy amount of PRPF31 rather than as much as possible?",
             "Too much may also harm the retina. No one has yet measured how much PRPF31 is too much, so researchers aim for a normal level."),
            ("Which approach aims to restore some sight after most rods and cones are gone?",
             "Optogenetics, which makes surviving cells in the retina sensitive to light. It works regardless of the gene."),
        ],
    },
    {
        "n": 5,
        "slug": "chapter-5",
        "title": "Becoming an Informed Participant",
        "time": "About 5 hours",
        "summary": "How research moves from the lab to the clinic and how to read the science yourself.",
        "outcome": "By the end of this chapter you'll understand how a treatment moves from the lab to the clinic, why natural history studies matter and how to read a scientific paper about PRPF31 (RP11).",
        "why": "Rare disease research depends on patients and families taking part in natural history studies, registries and trials. This chapter explains how that research works and how to read a scientific paper for yourself.",
        "steps": [
            {"n": 18, "type": "reading", "title": "NIH Clinical Research Trials and You: The Basics", "source": "National Institutes of Health", "time": "30 min",
             "url": "https://www.nih.gov/health-information/nih-clinical-research-trials-you/basics",
             "why": "What clinical trials are, how the four phases work and what to ask before joining one."},
            {"n": 19, "type": "course", "title": "Rare Disease Drug Development Series, Part 1: Foundations and Pre-Clinical Research", "source": "National Organization for Rare Disorders (NORD)", "time": "About 3 hours",
             "url": "https://learn.rarediseases.org/courses/rare-disease-drug-development-series/",
             "why": "Made with the FDA. Short videos on how rare disease treatments are developed, who does what and why natural history studies matter.",
             "note": "Free. You'll need to create an account. Part 1 has four sections, so it splits easily over several sittings; about 2.5 hours of it is video. Parts 2 and 3 cover drug review and clinical trials if you want to keep going. Certificate on completion."},
            {"n": 20, "type": "interactive", "title": "Know the Science: How To Make Sense of a Scientific Journal Article", "source": "National Institutes of Health (NCCIH)", "time": "15 min",
             "url": "https://www.nccih.nih.gov/health/know-science/make-sense-health-research",
             "why": "Walks through each part of a research paper and what to look for. Pair it with the five-minute method in step 22."},
            {"n": 21, "type": "paper", "title": "PRPF31-Retinitis Pigmentosa: Challenges and Opportunities for Clinical Translation", "source": "Aweidah and colleagues, Vision Research, 2023", "time": "1 to 1.5 hours",
             "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10872823/",
             "why": "A review of what is known about PRPF31 RP and the approaches to treating it. Start with the abstract and the figures.",
             "note": "The free version is the authors' accepted manuscript. As with any paper, check the authors' disclosures, where they list any links to companies."},
            {"n": 22, "type": "guide", "title": "Conversation Toolkit", "source": "PRPF31.org", "time": "5 min",
             "url": "/learn/toolkit/",
             "why": "Questions for your retina specialist, genetic counselor and researchers. Also a five-minute way to read an abstract and a glossary of the words you'll hear."},
        ],
        "optional": [
            {"type": "paper", "title": "Disrupted Alternative Splicing for Genes Implicated in Splicing and Ciliogenesis Causes PRPF31 Retinitis Pigmentosa", "source": "Buskin and colleagues, Nature Communications, 2018", "time": "About 1 hour",
             "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6185938/",
             "why": "A 2018 study that grew retinal cells and mini-retinas from patients' own cells and showed how splicing goes wrong in them.",
             "note": "As with any paper, check the authors' disclosures."},
            {"type": "paper", "title": "Cell-Autonomous Restoration of Splicing Homeostasis and RP11 Phenotype in Patient-Derived RPE and Retinal Organoids by PRPF31.AAV Gene Therapy", "source": "Elia and colleagues, Nature Communications, 2026", "time": "About 1 hour",
             "url": "https://doi.org/10.1038/s41467-026-78065-z",
             "why": "A recent study from the same research group. Adding a working copy of PRPF31 to cells grown from patients restored normal splicing and corrected signs of the disease in the dish.",
             "note": "As with any paper, check the authors' disclosures."},
            {"type": "course", "title": "EUPATI Open Classroom", "source": "European Patients' Academy on Therapeutic Innovation", "time": "Self-paced",
             "url": "https://learning.eupati.eu/",
             "why": "Free online courses on how medicines are researched, developed and approved, written for patients and patient advocates."},
            {"type": "paper", "title": "Our Own In-Depth Review of PRPF31 Research", "source": "PRPF31.org", "time": "Coming soon",
             "url": "", "why": "We're preparing a detailed review of what is known about PRPF31 and what isn't. We'll add it here once it's ready."},
        ],
        "terms": [
            ("Clinical trial", "A research study that tests a treatment in people."),
            ("Phase 1, 2, 3 and 4", "The stages of clinical trials, from first safety tests in a few people to large studies of whether a treatment works. Phase 4 follows people after a treatment is approved."),
            ("Natural history study", "A study that follows people over time, without treatment, to see how a condition changes."),
            ("Endpoint", "The measurement a trial uses to judge whether a treatment works."),
            ("Sham", "A pretend procedure given to a comparison group so that the patients and the doctors who check the results don't know who got the treatment."),
            ("Registry", "A database of people with a condition who agree to be contacted about research."),
            ("Abstract", "The short summary at the start of a scientific paper."),
            ("Peer review", "Checking of a paper by other experts before it is published."),
        ],
        "checks": [
            ("What is a natural history study for?",
             "It shows how the condition changes over time without treatment. That helps researchers choose what to measure in trials and sometimes gives a comparison for treated patients."),
            ("What does a phase 1 trial mainly test?",
             "Safety, usually in a small number of people."),
            ("Where in a paper can you find the main question and result quickly?",
             "In the abstract, especially its first and last sentences."),
        ],
    },
]

# Our own guides. "step" ties each guide to its place in the course.
GUIDES = [
    {
        "slug": "start-here",
        "step": 1,
        "title": "Start Here",
        "lede": "A one-page summary of PRPF31 (RP11), where the science stands and how this course works.",
        "body": """
## PRPF31 RP in Brief

Retinitis pigmentosa (RP) is a group of inherited conditions in which the light-sensing cells of the retina slowly lose function. PRPF31 is one of the genes that cause it. RP caused by PRPF31 is also called RP11, its older name.

Night vision usually goes first, most often in childhood or the teenage years. Side vision then narrows over many years. Central vision tends to last longest. Some people keep good reading vision until a late stage. The pace varies a great deal, even within one family.

PRPF31 RP is dominant: one changed copy of the gene is enough to put someone at risk. Each child of a person with the change has a 50% chance of inheriting it. Some people with the change never develop symptoms, which Chapter 3 explains.

Two complications are common in PRPF31 RP: cataracts and swelling in the center of the retina, called cystoid macular edema (CME). Both can often be treated, which is one reason regular check-ups with a retina specialist matter.

## Where the Science Stands

There is no approved treatment for PRPF31 RP yet. Several approaches are being studied, though, with one already in clinical trials. Because most PRPF31 changes lead to the same problem (too little of one protein), a single approach could help most of us. Researchers can also grow retinal cells from patients' own cells and test treatments on them.

Nobody can say yet when a treatment will be available. Until then, it helps to keep up with regular check-ups and to take part in research studies that follow people with PRPF31 RP over time, since researchers use them to plan trials.

## How to Use This Course

- The five chapters build on each other, so it's best to go in order. The steps are numbered from 1 to 22.
- Each chapter takes between half an hour and a few hours. Spread them over days or weeks.
- Tick off each step as you go. Your progress is saved in this browser, so you can pick up where you left off.
- If your eyes tire, turn on captions, pause videos whenever you like and use your browser's zoom to make any page bigger.
- The Conversation Toolkit in step 22 has questions to take to appointments.

> This course is for general learning and isn't medical advice. Your retina specialist and genetic counselor know your situation and are the right people to ask about your own eyes, results and family.
""",
        "sources": [
            ("Eriksen and colleagues. Characterising PRPF31-associated retinal dystrophy: clinical insights from baseline data in a natural history study. Acta Ophthalmologica, 2025.", "https://pubmed.ncbi.nlm.nih.gov/40977613/"),
            ("MedlinePlus: Retinitis pigmentosa.", "https://medlineplus.gov/genetics/condition/retinitis-pigmentosa/"),
        ],
    },
    {
        "slug": "messages-and-amounts",
        "step": 9,
        "title": "Faulty Messages and Why Amounts Matter",
        "lede": "How cells deal with faulty messages and why having too little of a protein can cause disease.",
        "body": """
## Cells Check Their Messages

Each time a cell uses a gene, it makes a working copy in RNA, edits it by splicing and then reads it to build a protein. Mistakes are costly, so cells check their messages before using them.

One check looks for a stop signal in the wrong place. Every protein recipe ends with a stop signal. If a gene change puts a stop signal too early, the cell usually destroys the message before much protein is made. Scientists call this nonsense-mediated decay. It protects the cell from half-finished proteins that could do harm.

## What This Means for PRPF31 (RP11)

Many PRPF31 changes create an early stop signal, either directly or by throwing off the splicing. In a study of people with six different PRPF31 changes, most of the messages from the changed copy were destroyed this way. The researchers found no shortened protein either, so the changed copy was making very little protein of any kind rather than a harmful one.

This is why most treatment research for PRPF31 RP aims to raise the amount of the normal protein.

## Why Amounts Matter

Cells can turn genes up or down as well as on and off, making more of some proteins and less of others depending on the type of cell and what it needs at the time. How much a gene is used is called gene expression.

For most genes, one working copy makes enough protein and losing the other copy causes no harm. For some genes, though, half the usual amount isn't enough, which is called haploinsufficiency. PRPF31 is one of these genes, at least in the retina.

Too much of a protein can also cause harm, which matters for how treatments are dosed (Chapter 4 comes back to this).
""",
        "sources": [
            ("Rio Frio and colleagues. Premature termination codons in PRPF31 cause retinitis pigmentosa via haploinsufficiency due to nonsense-mediated mRNA decay. Journal of Clinical Investigation, 2008.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2262031/"),
        ],
    },
    {
        "slug": "what-prpf31-does",
        "step": 10,
        "title": "What PRPF31 Does",
        "lede": "The job of the PRPF31 (RP11) gene in the cell, why half isn't enough, why some people with a change keep their sight and why the type of change can matter.",
        "body": """
## A Part of the Editing Machine

In Chapter 2 we met the spliceosome, the machine that edits a gene's message by cutting out introns and joining exons. The spliceosome is assembled from smaller parts each time it is used. The PRPF31 protein holds one of its main parts together, a unit built from three smaller pieces. Without enough PRPF31, fewer of these units are put together and the machine works less well.

PRPF31 is needed in every cell of the body. In mice, losing both copies of the gene is fatal before birth. People with PRPF31 RP have one changed copy and one healthy copy.

## Why Half Isn't Enough

Most PRPF31 changes stop the changed copy from making working protein. The healthy copy keeps working, but on its own it can't make enough for the retina. This is haploinsufficiency: half the usual dose isn't enough.

The rest of the body seems to manage with less, but the retina doesn't (the next guide looks at why).

A few changes, mostly ones that swap a single building block of the protein, may behave differently. Researchers still debate whether some of them also interfere with the protein made by the healthy copy.

## Why Some People With a Change Keep Their Sight

Some people with a PRPF31 change never notice any loss of sight. Doctors call this incomplete penetrance. It's why PRPF31 RP can seem to skip a generation: a parent with normal sight can still pass the change on.

The main reason seems to be how hard the healthy copy works. People whose healthy copy makes more protein are more likely to stay free of symptoms. Inherited differences in our DNA, some right next to the gene and some in other genes, act like a dimmer on the healthy copy.

The best studied is a short stretch of repeated DNA next to the gene, called MSR1, which comes in a three-copy or a four-copy version. The four-copy version drives the gene harder: in one study, none of the 42 people with symptoms had it, while 8 of the 29 people without symptoms did.

Another gene, CNOT3, can act as a brake on PRPF31 and how much of it a person makes may also play a part. The evidence for CNOT3 comes from fewer and smaller studies, though. Neither MSR1 nor CNOT3 explains every family and researchers are still looking for other factors.

## Kinds of PRPF31 Changes

A genetic test report names the specific change in the PRPF31 gene, often along with its type. These are the main types found in PRPF31, with the names reports use in brackets:

- Single-letter changes that put a stop signal in the wrong place (nonsense variants).
- Small insertions or deletions that throw the recipe out of step from that point on (frameshift variants).
- Changes in or near introns that confuse the editing machine's cutting signals, so the message is cut in the wrong place (splicing or splice-site variants).
- Large deletions that remove part or all of the gene (copy number variants). Not every test looks for these.
- Changes that swap one building block of the protein for another (missense variants).

## Why the Type of Change Can Matter

Treatments that raise the amount of PRPF31, either by turning up the healthy copy or by adding a new working copy, should work whatever the change. Treatments that repair the changed copy itself, for example by correcting how it is spliced, fit only certain changes. Chapter 4 covers both.
""",
        "sources": [
            ("Rio Frio and colleagues. Premature termination codons in PRPF31 cause retinitis pigmentosa via haploinsufficiency due to nonsense-mediated mRNA decay. Journal of Clinical Investigation, 2008.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2262031/"),
            ("Rose and colleagues. Transcriptional regulation of PRPF31 gene expression by MSR1 repeat elements causes incomplete penetrance in retinitis pigmentosa. Scientific Reports, 2016.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4725990/"),
            ("Venturini and colleagues. CNOT3 is a modifier of PRPF31 mutations in retinitis pigmentosa with incomplete penetrance. PLoS Genetics, 2012.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3493449/"),
            ("Wheway and colleagues. Mutation spectrum of PRPF31, genotype-phenotype correlation in retinitis pigmentosa, and opportunities for therapy. Experimental Eye Research, 2020.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7065041/"),
        ],
    },
    {
        "slug": "why-the-retina",
        "step": 11,
        "title": "Why Mostly the Retina",
        "lede": "PRPF31 (RP11) is needed in every cell, yet the disease shows up mainly in the retina. Nobody knows for certain why, but researchers have several explanations.",
        "body": """
The explanations below don't rule each other out and more than one may turn out to be true.

## A Very Busy Tissue

The retina may need more splicing than most tissues. Rods renew the light-catching part of the cell all the time and shed the oldest tips every day, which takes a constant supply of new proteins. One study found higher levels of some of the splicing machine's RNA parts in the retina than in other tissues. If the retina runs its editing machine close to full capacity, a shortfall would show there first.

## Some Genes Are Hit Harder

Splicing may not fail evenly across all genes. In retinal cells grown from patients' own cells, many of the genes most affected were ones needed for cilia. These are slender structures on the surface of cells. In rods and cones, a cilium forms the light-catching part of the cell. The support cells beneath them have cilia too. A 2018 study found this in cells from four people with PRPF31 RP.

## The Support Layer May Struggle First

The RPE, the layer of support cells beneath the rods and cones, has a demanding daily job: it clears away the tips the rods and cones shed. In mice with changes in PRPF31 and related splicing genes, the damage that appears late in life is mainly in the RPE, while the rods and cones are largely spared. In people, rods and cones are clearly lost, so whether the RPE or the light-sensing cells fail first is still debated.

## What We Know and What We Don't

PRPF31 is needed in every cell, the disease shows up in the retina and for most changes the problem comes down to too little PRPF31 protein. Why the retina is where that shortage shows is not settled. It matters for treatment, because it decides which cells a treatment needs to reach.
""",
        "sources": [
            ("Tanackovic and colleagues. PRPF mutations are associated with generalized defects in spliceosome formation and pre-mRNA splicing in patients with retinitis pigmentosa. Human Molecular Genetics, 2011.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3090192/"),
            ("Buskin and colleagues. Disrupted alternative splicing for genes implicated in splicing and ciliogenesis causes PRPF31 retinitis pigmentosa. Nature Communications, 2018.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6185938/"),
            ("Graziotto and colleagues. Three gene-targeted mouse models of RNA splicing factor RP show late-onset RPE and retinal degeneration. Investigative Ophthalmology and Visual Science, 2011.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3053274/"),
            ("Aweidah and colleagues. PRPF31-retinitis pigmentosa: challenges and opportunities for clinical translation. Vision Research, 2023.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10872823/"),
        ],
    },
    {
        "slug": "eye-tests",
        "step": 13,
        "title": "Eye Tests Explained",
        "lede": "What each common eye test shows, what it's like to take and why researchers care about it.",
        "body": """
Most of us with RP have many of these tests over the years. Knowing what each one measures makes the results easier to follow. Several of the same tests are used in clinical trials to judge whether a treatment works.
""",
        "tests": [
            ("Visual Acuity (VA or BCVA)",
             "How sharp your central vision is, measured by reading letters on a chart. Reports often give best-corrected visual acuity (BCVA), measured with your glasses or contacts on. Trials usually count the letters read on a standard chart called the ETDRS chart.",
             "Reading smaller and smaller letters, one eye at a time.",
             "It is familiar and easy to compare between clinics. In RP it often changes late and slowly, so on its own it can miss earlier changes."),
            ("Low-Luminance Visual Acuity (LLVA)",
             "How well you read the letter chart when the light is dimmed, usually with a dark filter in front of the eye. It's also called low-light visual acuity. The gap between your normal score and your low-light score is called the low-luminance deficit (LLD).",
             "The same letter chart, seen through a gray filter.",
             "It is closer to the problems many of us notice first. It is also being used as a measure in clinical trials."),
            ("Visual Fields (VF)",
             "How far your side vision reaches and where the gaps are. The two common versions are Goldmann, where a light moves in from the edge until you see it, and Humphrey, where lights flash at fixed spots.",
             "You look at a central point and press a button each time you see a light appear off to the side. It takes concentration and can be tiring.",
             "Field loss affects daily life in RP a great deal, especially getting around. It can also decide legal blindness: in the US, a field no wider than 20 degrees in the better eye counts, even when central vision is still sharp."),
            ("Full-Field Stimulus Threshold (FST)",
             "The dimmest flash of light your whole retina can detect.",
             "After resting in the dark, you press a button whenever you see a faint flash.",
             "It still works when vision is very limited, which makes it useful even in the late stages of RP."),
            ("Electroretinogram (ERG)",
             "The electrical response of the retina's cells to flashes of light. Rod and cone responses can be measured separately. Reports may say full-field ERG (ffERG), which measures the whole retina, or multifocal ERG (mfERG), which measures the center.",
             "Drops widen the pupils and sometimes numb the eyes. After time in the dark, a thin sensor rests on or near the eye while you watch flashes of light.",
             "It can pick up changes early, sometimes before symptoms. Once the responses become too small to record, it is less useful for tracking."),
            ("Optical Coherence Tomography (OCT)",
             "A cross-section image of the retina, layer by layer, made with light. It also shows swelling in the center of the retina (CME). Reports may say SD-OCT, short for spectral-domain OCT, the type most clinics use now.",
             "You rest your chin and look at a target for a few seconds at a time. The whole scan takes a few minutes and nothing touches the eye.",
             "Researchers watch one bright band in the image, the ellipsoid zone (EZ), which marks healthy light-sensing cells. In RP the EZ shrinks over time, so many trials use it to see whether a treatment slows the disease."),
            ("Fundus Autofluorescence (FAF)",
             "A photograph of the back of the eye that uses the natural glow of the retina's cells. In many people with RP it shows a ring marking the edge of the healthier central area.",
             "A bright flash while you look into a camera. The afterimage fades within a minute or two.",
             "The ring tends to shrink as RP progresses, which gives another way to track change."),
            ("Microperimetry (MP)",
             "How sensitive specific spots in your central retina are, while a camera tracks your eye.",
             "Like a visual field test, but focused on the center and longer. You press a button for each light you see.",
             "It can show small changes in a defined area. A version done in the dark tests the rods, but people with more advanced RP often can't complete it."),
        ],
        "after": """
The American Academy of Ophthalmology's page on [optical coherence tomography](https://www.aao.org/eye-health/treatments/optical-coherence-tomography) includes a short video of the scan.

> Ask for copies of your results and keep them together. Over the years they build into a record of your own eyes, which can help if you're ever considered for a clinical trial.
""",
        "sources": [
            ("National Eye Institute: Retinitis Pigmentosa.", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/retinitis-pigmentosa"),
            ("American Academy of Ophthalmology: What Is Optical Coherence Tomography?", "https://www.aao.org/eye-health/treatments/optical-coherence-tomography"),
            ("Aweidah and colleagues. PRPF31-retinitis pigmentosa: challenges and opportunities for clinical translation. Vision Research, 2023.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10872823/"),
            ("Eriksen and colleagues. Characterising PRPF31-associated retinal dystrophy: clinical insights from baseline data in a natural history study. Acta Ophthalmologica, 2025.", "https://pubmed.ncbi.nlm.nih.gov/40977613/"),
            ("Wood and colleagues. Low luminance visual acuity and low luminance deficit in choroideremia and RPGR-associated retinitis pigmentosa. Translational Vision Science & Technology, 2021.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7900861/"),
            ("US Social Security Administration: Meaning of blindness as defined in the law (20 CFR 404.1581).", "https://www.ssa.gov/OP_Home/cfr20/404/404-1581.htm"),
        ],
    },
    {
        "slug": "raising-prpf31",
        "step": 16,
        "title": "How Treatments Could Raise PRPF31",
        "lede": "The main approaches being studied for PRPF31 (RP11) and for RP in general, described by type.",
        "body": """
There is no approved treatment for PRPF31 RP yet. Everything on this page is still being researched and none of it has been proven safe and effective for PRPF31 RP. We don't endorse any company, treatment or trial.

Most PRPF31 changes leave cells with too little PRPF31 protein, so most approaches built for PRPF31 aim to raise the amount.

## Turn Up the Healthy Copy

The healthy copy works normally, so one route is to help it produce more. One way uses antisense oligonucleotides (ASOs): short, made-to-order strands of genetic material that change how a gene's message is handled. An ASO can lower one of the natural brakes on PRPF31, such as CNOT3, so the healthy copy makes more. ASOs are usually given as repeated injections into the eye. An approach of this kind is in clinical trials for PRPF31 RP.

Researchers hope that working through the healthy copy will keep PRPF31 near a natural level, but that hasn't been shown yet.

## Add a Working Copy

Gene therapy delivers a new, working copy of PRPF31 to the retina. The copy travels inside a modified virus, most often a type called AAV (adeno-associated virus), which can carry a gene into cells but can't cause disease.

Most gene therapies for inherited retinal diseases are injected under the retina during surgery, which places the treatment right next to the light-sensing cells and the support layer. Injecting into the gel that fills the eye is simpler, but with today's delivery viruses, called vectors, less of the treatment reaches those cells. Researchers are developing vectors designed to reach them from the gel.

In the lab, adding a working copy has restored normal splicing in retinal cells and mini-retinas grown from patients' own cells and has protected the retina in a mouse model. It has not yet been tested in people with PRPF31 RP.

As of late 2026, the only approved gene therapy for an inherited retinal disease treats changes in a different gene called RPE65. It is also injected under the retina and shows that the approach can work in the eye.

## Repair the Changed Copy

Some changes disrupt how the changed copy is spliced. For these, an ASO can be designed to steer the editing machine back to the right place, so the changed copy makes working protein again. Researchers have shown this partly correcting one such change in patient cells, though each design fits only certain changes.

## Edit the Gene

Gene editing tools such as CRISPR change DNA directly. For a condition caused by too little protein, editing is harder to apply than adding a copy or turning up the healthy one. For PRPF31 it remains at an early research stage.

## Approaches That Work for Any Gene

Some approaches don't depend on the gene at all, so they could help people with PRPF31 RP along with many others.

- Treatments that protect the cells, such as antioxidants, aim to help light-sensing cells survive longer. Antioxidants are being tested in large trials in RP.
- Optogenetics makes surviving cells in the retina sensitive to light, with the aim of restoring some sight after most rods and cones are gone. Trials so far have enrolled people with severe vision loss.
- Cell therapies add new cells to the eye, while retinal implants are tiny electronic devices that stand in for lost cells. Both are mostly aimed at later stages of the disease.

Which approach fits depends on how much vision someone still has: treatments that slow vision loss need living light-sensing cells, while those that restore some sight are aimed at later stages.

## How Much Is Enough and How Much Is Too Much

Nobody knows yet how much extra PRPF31 is too much, because no published study has tested it.

There is reason for caution: in mice, making about a quarter more rhodopsin (a different retinal protein) than normal caused the retina to degenerate. That's why researchers aim to bring PRPF31 back to a healthy level rather than as high as possible.

Studies that added PRPF31 to cells and mice have not reported harm, but none was designed to find the upper limit, so it remains an open question.
""",
        "sources": [
            ("Aweidah and colleagues. PRPF31-retinitis pigmentosa: challenges and opportunities for clinical translation. Vision Research, 2023.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10872823/"),
            ("Elia and colleagues. Cell-autonomous restoration of splicing homeostasis and RP11 phenotype in patient-derived RPE and retinal organoids by PRPF31.AAV gene therapy. Nature Communications, 2026.", "https://doi.org/10.1038/s41467-026-78065-z"),
            ("Xi and colleagues. Gene augmentation prevents retinal degeneration in a CRISPR/Cas9-based mouse model of PRPF31 retinitis pigmentosa. Nature Communications, 2022.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9744804/"),
            ("Czech Academy of Sciences: Researchers correct genetic defect associated with retinitis pigmentosa using modified RNA molecules.", "https://www.avcr.cz/en/news-archive/Researchers-Correct-Genetic-Defect-Associated-with-Retinitis-Pigmentosa-Using-Modified-RNA-Molecules/"),
            ("Venturini and colleagues. CNOT3 is a modifier of PRPF31 mutations in retinitis pigmentosa with incomplete penetrance. PLoS Genetics, 2012.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3493449/"),
            ("Tan and colleagues. The relationship between opsin overexpression and photoreceptor degeneration. Investigative Ophthalmology and Visual Science, 2001.", "https://pubmed.ncbi.nlm.nih.gov/11222515/"),
        ],
    },
    {
        "slug": "toolkit",
        "step": 22,
        "title": "Conversation Toolkit",
        "lede": "Questions to bring to appointments, a quick way to read a scientific paper and a glossary of the words you'll hear.",
        "body": """
## Questions for Your Retina Specialist

- Which tests will you track over time and how have my results changed since my last visit?
- Do I have swelling in the center of the retina (CME) or a cataract? If so, what can be done?
- Which of my results would matter if I were considered for a clinical trial?
- Can I have copies of my test results and scans?
- Are there clinical trials or natural history studies I might fit, here or elsewhere?
- Are there supplements or medicines I should avoid?
- What help is available for low vision, getting around and driving?

## Questions for Your Genetic Counselor

- What exactly does my report say and how confident is the lab in its classification?
- Did the test look for large deletions in PRPF31 (RP11)?
- If my result is a VUS, how will I hear if it's reclassified?
- What does this mean for my children, parents and siblings, including those with normal sight?
- Should relatives have an eye exam, genetic testing or both? When?
- What options are there for planning a family?
- Should I join a registry? If so, which one?

## Questions for a Researcher

- What question is your study trying to answer?
- Is the work in cells, animals or people?
- Would your approach work for any PRPF31 change or only some?
- What would it take to move to the next stage?
- How can patients and families help?
- Where will the results be shared, including results that don't pan out?

## Reading an Abstract in Five Minutes

1. Read the title and the last sentence first. Together they usually give you the question and the answer.
2. Find out who or what was studied (patients, animals or cells) and how many.
3. Look for the main result in numbers. A change in what, by how much and compared with what?
4. Check how sure the authors are. Words like "may", "suggests" and "preliminary" mean the finding isn't settled.
5. Note the date and the journal. Then look for whether other groups have found the same thing.

For a fuller walk-through of a whole paper, see the NIH guide in step 20.
""",
        "glossary": [
            ("AAV", "Adeno-associated virus: a modified virus used to deliver genes into cells. It is the most common delivery vehicle for eye gene therapy."),
            ("Abstract", "The short summary at the start of a scientific paper."),
            ("Allele", "One version of a gene. We each have two, one from each parent."),
            ("Antisense oligonucleotide (ASO)", "A short, made-to-order strand of genetic material that changes how a gene's message is handled."),
            ("Autosomal dominant", "An inheritance pattern in which one changed copy of a gene on a non-sex chromosome is enough to cause a condition."),
            ("Cataract", "Clouding of the eye's lens. Common in RP and treatable with surgery."),
            ("Cell model", "Cells grown in the lab to study a disease or test a treatment."),
            ("Chromosome", "A tightly packed bundle of DNA. Most of our cells have 23 pairs."),
            ("Cilium", "A slender structure on the surface of a cell. In rods and cones, a cilium forms the light-catching part of the cell. Plural: cilia."),
            ("Clinical trial", "A research study that tests a treatment in people."),
            ("ClinVar", "A free public database where labs share how they classify gene changes."),
            ("CNOT3", "A gene whose product can act as a brake on PRPF31."),
            ("Cones", "Light-sensing cells that work in bright light and give sharp central vision and color."),
            ("Copy number variant (CNV)", "A change in which a larger piece of DNA, such as part or all of a gene, is missing or repeated."),
            ("Cystoid macular edema (CME)", "Swelling in the center of the retina. Common in PRPF31 RP and often treatable."),
            ("DNA", "The molecule that carries our genetic instructions."),
            ("Dominant", "A pattern in which one changed copy of a gene is enough to cause a condition."),
            ("Electroretinogram (ERG)", "A test that records the retina's electrical response to flashes of light."),
            ("Ellipsoid zone (EZ)", "A band on an OCT scan that marks healthy light-sensing cells. It shrinks as RP progresses."),
            ("Endpoint", "The measurement a clinical trial uses to judge whether a treatment works."),
            ("ETDRS chart", "The standard letter chart used to measure visual acuity in clinical trials. The name comes from the study that introduced it, the Early Treatment Diabetic Retinopathy Study."),
            ("Exon", "A part of a gene's message that is kept after splicing."),
            ("Frameshift variant", "An insertion or deletion of DNA letters that throws the rest of the recipe out of step, usually leading to an early stop signal."),
            ("Full-field stimulus threshold (FST)", "A test of the dimmest flash of light the whole retina can detect."),
            ("Fundus autofluorescence (FAF)", "A photograph of the back of the eye that uses the natural glow of the retina's cells."),
            ("Gene", "A stretch of DNA that holds the recipe for one product, usually a protein."),
            ("Gene editing", "Changing DNA directly, for example with CRISPR."),
            ("Gene expression", "How much a gene is used and so how much of its product a cell makes."),
            ("Gene therapy", "A treatment that adds, replaces or changes genetic material in cells."),
            ("Gene-agnostic", "Describes a treatment that works regardless of which gene causes the condition."),
            ("Genetic counselor", "A health professional trained to explain genetic test results and what they mean for a family."),
            ("Haploinsufficiency", "When one working copy of a gene can't make enough of its product."),
            ("Incomplete penetrance", "When some people with a gene change never develop symptoms."),
            ("Induced pluripotent stem cells (iPSCs)", "Adult cells, such as skin or blood cells, turned back into stem cells that can become almost any type of cell, including retinal cells."),
            ("Inherited retinal disease (IRD)", "Any eye condition that affects the retina and is caused by gene changes."),
            ("Intravitreal injection", "An injection into the clear gel that fills the eye."),
            ("Intron", "A part of a gene's message that is cut out during splicing."),
            ("Isogenic control", "A copy of a patient's cell line in which the gene change has been corrected, so the two differ only in that change."),
            ("Low-luminance visual acuity (LLVA)", "A letter-chart test done in dim light, usually with a dark filter. Also called low-light visual acuity."),
            ("Microperimetry (MP)", "A test of how sensitive specific spots in the central retina are."),
            ("Missense variant", "A single-letter change that swaps one building block of the protein for another."),
            ("MSR1", "A short repeated stretch of DNA next to PRPF31. A four-copy version helps the healthy copy work harder."),
            ("Mutation", "A gene change. Many reports and doctors still use this word."),
            ("Natural history study", "A study that follows people over time, without treatment, to see how a condition changes."),
            ("Nonsense variant", "A single-letter change that creates a stop signal too early in the recipe."),
            ("Nonsense-mediated decay", "A quality check in which cells destroy messages that have a stop signal too early."),
            ("Optical coherence tomography (OCT)", "A scan that uses light to make a cross-section picture of the retina."),
            ("Optogenetics", "A gene-agnostic approach that makes surviving cells in the retina sensitive to light."),
            ("Pathogenic variant", "A gene change judged to cause disease. A likely pathogenic variant has strong but not conclusive evidence."),
            ("Phase 1, 2, 3 and 4", "The stages of clinical trials, from first safety tests in a few people to large studies of whether a treatment works. Phase 4 follows people after a treatment is approved."),
            ("Photoreceptors", "The light-sensing cells of the retina: the rods and cones."),
            ("Protein", "A molecule built from a gene's recipe. Proteins do most of the work in our cells."),
            ("PRPF31", "The gene whose protein helps hold the cell's splicing machine together."),
            ("Registry", "A database of people with a condition who agree to be contacted about research."),
            ("Retina", "The light-sensing tissue lining the back of the eye."),
            ("Retinal organoid", "A tiny, simplified retina grown in the lab from stem cells, sometimes called a mini-retina."),
            ("Retinal pigment epithelium (RPE)", "The layer of support cells beneath the rods and cones."),
            ("Retinitis pigmentosa (RP)", "A group of inherited conditions in which the retina's light-sensing cells slowly lose function."),
            ("RNA", "A working copy of a gene that the cell reads to build a protein."),
            ("Rods", "Light-sensing cells that work in dim light and cover most of our side vision."),
            ("RP11", "The older name for RP caused by changes in PRPF31."),
            ("Splicing variant", "A change that disrupts how a gene's message is cut and joined. Reports often call those at or near the edge of an intron splice-site variants."),
            ("Spliceosome", "The cell's editing machine for splicing."),
            ("Splicing", "The editing step that cuts the introns out of a gene's message and joins the exons."),
            ("Subretinal injection", "An injection under the retina, given during eye surgery."),
            ("Variant", "A difference in a gene's DNA. A disease-causing change is often called a pathogenic variant on test reports."),
            ("Variant of uncertain significance (VUS)", "A gene change that can't yet be classified as harmful or harmless."),
            ("Vector", "The delivery vehicle, often a modified virus, that takes a gene into cells."),
            ("Visual acuity (VA)", "How sharp your central vision is, measured with a letter chart. Best-corrected visual acuity (BCVA) is measured with glasses or contacts on."),
            ("Visual field (VF)", "How much you can see around you while looking straight ahead."),
        ],
        "sources": [],
    },
]
