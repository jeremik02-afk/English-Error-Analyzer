# Individual oral presentation practice

Presenter: Jeremik Gittens

Target: 3–5 minutes, plus the demonstration. The script has about 400 words. Rehearse aloud with a timer and explain the ideas in your own words.

## Slide 1: Introduction

Good evening, Professor Luque. My name is Jeremik Gittens, and I am a Big Data student. My project is called English Error Analyzer. It uses a small Python analysis to support English education. My question is: how do selected grammar error patterns differ between two learner corpora, and how can teachers use those patterns to plan practice?

## Slide 2: English learning need

The educational problem is choosing useful grammar topics when class time is limited. I focus on articles and other determiners, prepositions, verb tense, noun number, verb form, and subject-verb agreement. A teacher can use the results to select exercises, then check whether the current class needs those exercises. For example, students can change I bought book to I bought a book and explain the missing article.

## Slide 3: Data and methodology

I used real secondary data from an academic paper published in 2019. My CSV contains twenty-five category rows. The published statistics summarize fifty-two thousand six hundred seventy-one FCE edits and forty-four thousand four hundred eighty-two NUCLE edits. I did not process individual essays. Pandas validates the data, selects six categories, and calculates the differences. Matplotlib produces two charts. The project contains no personal learner information.

## Slide 4: Comparison of grammar shares

This chart compares each category as a share of all annotated edits in its corpus. Among my six selected categories, prepositions have the largest FCE share, at eleven point two one percent. Determiners have the largest NUCLE share, at fifteen point nine eight percent. The six categories together represent thirty-six point five two percent of FCE edits and forty-five point seven seven percent of NUCLE edits. These percentages describe corrections, not students.

## Slide 5: Differences in percentage points

The second chart shows NUCLE minus FCE in percentage points. The largest positive difference is for determiners: fifteen point nine eight minus ten point eight six equals five point one two points. Noun number also has a higher share in NUCLE. Prepositions have a higher share in FCE, so their difference is negative. Different learners and annotation practices can affect these patterns. The comparison does not establish a cause.

## Slide 6: Recommendations and conclusion

I recommend using a short class assessment before choosing practice topics. Students can correct articles, prepositions, plurals, and tenses, explain each rule, and try a similar exercise later. This project suggests activities, but it has not measured learning improvement. Its contribution is a repeatable way to turn published data into understandable charts. ChatGPT and Codex assisted with preparation. I will now demonstrate the CSV, the program, and the outputs. Thank you.

## Demonstration after the talk
1. Open data/grammar_errors.csv and explain one row.
2. Run bash run.sh.
3. Show both charts in output/.
4. Explain that 15.98 - 10.86 = 5.12 percentage points.
5. Describe one article or plural-noun exercise and its answer.

## Questions and short answers
- Did you process 97,153 individual records? No. My CSV has 25 aggregate category rows. The publication summarizes 97,153 edits across the two corpora.
- Are the data real? They are published aggregate statistics from Bryant et al. (2019), Table 4.
- Why select these six categories? They connect to teachable grammar topics. They are not the six largest categories overall.
- What is Pandas? A Python library for reading, checking, filtering, and calculating with tables.
- Why use Matplotlib? It creates the two comparison charts and saves them as PNG files.
- Does the chart measure students? It measures shares of annotated edits, not students or errors per word.
- What does a negative gap mean? The category has a lower share in NUCLE than in FCE.
- Did the activities improve learning? That has not been tested. A future classroom evaluation could measure it.
- Why call this a Big Data project if the file is small? It applies data-analysis skills from my program to a small educational project, as the assignment permits. It is not a large-scale processing system.
- What did AI do? ChatGPT/Codex assisted with preparation, code, drafting, and checks. I am responsible for understanding the project.
