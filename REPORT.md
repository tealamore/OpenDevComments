## Summary

In this report, we investigate potential causes of the different amounts of comments left on change requests. We propose 3 hypotheses. Hypothesis 1 theorizes there is a positive relationship between change request size and the number of comments. We found there is a weak positive correlation between the two variables. Hypothesis 2 and 3 remain relatively untested and need further work to prove or disprove. 

## Dataset 

We collected all change requests available on [opendev.org](https://review.opendev.org/) that were merged or marked as abandoned during the month of November 2026. We collected information about the change request and comments left on it. The dataset consists of 4201 change requests and 17489 comments. 

## Comment Distributions

1. Figure 1 - Number of comments: This plot shows the distribution of comments across changes. A large share of change requests (39.7%) receive no comments. 

![Figure 1 - Number of comments histogram](figures/number_of_comments_histogram.png)

## Hypotheses 

**H1.** There is a positive relationship between change request size and the number of comments. 

**Verdict:** Supported.

**Figure 2 - Average number of comments based on t-shirt size of change request:** This chart helps visualize the relationship between comments and the amount of modifications made in a change request. The binning of modifications to t-shirt size comes from Gerrit's own implementation [\[1\]](https://issues.gerritcodereview.com/issues/40007892). Note: A t-shirt size of `U` is defined as 0 modifications. This figure suggests there may be a positive relationship between comments and modifications. 

![Figure 2 - Comments per t-shirt size](figures/tshirt_sizes_barplot.png)

Further, using Spearman's rank correlation, we find that the correlation between the number of modifications (insertions + deletion) and number of comments is 0.31 showing a weak positive correlation. 

---

**H2.** The number of comments are similar within a repository, but different between repositories. 

**Verdict:** Partially supported.

**Figure 3 - Strip plot showing comments for 10 repositories:** This chart helps visualize the differing amounts of comments on change requests for each repository. We sampled the top 10 repositories with the most change requests in the study period. While most center around <10 comments, some repositories do show the tendency to have significantly more comments than others. 

![Figure 3 - Comments by repository](figures/comments_by_repo_stripplot.png)

---

**H3.** Comment amounts are similar for a specific commenter, but different between commenters.

**Verdict:** Partially supported.

**Figure 4 - Strip plot showing comments for 10 commenters:** This chart helps visualize the difference in commenting between 10 commenters. We sampled the top 10 people who commented the most across the data sample. In this chart, we can see that there are some commenters who leave more comments than the others. 

![Figure 4 - Comments by reviewer](figures/comments_by_commenter_stripplot.png)

## Case studies

For these case studies, we will categorize each comment left following the categories set by [Goldman et al. 2025](https://doi.org/10.1109/ASE63991.2025.00312). Each comment will be categorized into being a comment about: Code Readability, Code Bugs, Maintainability, Code Design, No Issue. 

---

**Case 1:** Change request with no modifications and has comments (tests H1)

**Change:** [openstack/election #1014592](https://review.opendev.org/c/openstack/election/+/1014592). 2 patch sets, 0 modifications (U), 3 comments from 2 commenters. 

Comment breakdown:

| Category    | Count |
| -------- | ------- |
| Code Readability  | 0    |
| Code Bugs | 0     |
| Maintainability    | 3    |
| Code Design | 0     |
| No Issue    | 0    |

Change request created a series of empty directories. The comments were discussing creating another directory. 

**Verdict for H1:** Not predicted. The expectation was that a change with no modifications would lead to no comments. 

---

**Case 2:** XL change request but with limited comments (tests H1) 

**Change:** [airship/promenade #1017864](https://review.opendev.org/c/airship/promenade/+/1017864). 14 patch sets, 3859 modifications (XL), 2 comments from 1 commenter. 

Comment breakdown:

| Category    | Count |
| -------- | ------- |
| Code Readability  | 0    |
| Code Bugs | 0     |
| Maintainability    | 0    |
| Code Design | 0     |
| No Issue    | 2    |

The owner of the change request was also the only reviewer. All comments left were to re-run the tests via "recheck". 

**Verdict for H1:** Not predicted. The expectation was that a change with many modifications would lead to more comments. However, with the owner of the change being the reviewer could explain this contradiction. 

---

**Case 3:** Low comment count in a high comment count repository (tests H2) 

**Change:** [openstack/networking-generic-switch #1017899](https://review.opendev.org/c/openstack/networking-generic-switch/+/1017899). 3 patch sets, 6 modifications (XS), 0 comments. 

Comment breakdown:

| Category    | Count |
| -------- | ------- |
| Code Readability  | 0    |
| Code Bugs | 0     |
| Maintainability    | 0    |
| Code Design | 0     |
| No Issue    | 0    |

The modification was solely updating the `requirements.txt` file.

**Verdict for H2:** Not predicted. Since the repository has a higher average number of comments, H2 would expect this change request to have more comments. 

---

**Case 4:** Low comment count by a commenter with a high comment average (tests H3) 

**Change:** [openstack/nova #1011683](https://review.opendev.org/c/openstack/nova/+/1011683). 2 patch sets, 102 modifications (M), 6 comments by 3 commenters. 

Comment breakdown:

| Category    | Count |
| -------- | ------- |
| Code Readability  | 0    |
| Code Bugs | 0     |
| Maintainability    | 3    |
| Code Design | 1     |
| No Issue    | 2    |

**Verdict for H3:** Not predicted. However, the high commenter in this change request specifically requested future work be done to address some limitations. Perhaps a deferring work could be a way to minimize excessive commenting. 

---

## Conclusion

In this report, we proposed three hypotheses. **H1** seemed to have the strong support. For example in case study 3, H1 was able to predict correctly that such a small change with have limited amounts of comments. Based on the case studies explored, a more thorough analysis of what is discussed in comments can better predict if a change request will have a high comment count. 

## Limitations 

**Data cleanup.** The only bot removed from the comments was Zuul. There may be other bots in the dataset that could be filtered. Further in terms of data cleanup, it would be beneficial to remove all the comments saying "recheck" to re-run the CI/CD pipeline. 

**Data collection.** This sample includes over 4000 change requests and is constrained to only November 2026. More data is needed to see how well these results generalize. As per the prompt, we collected all closed changed requests, both merged and abandoned. While not tested in this study, it is possible that commenting patterns may be different between merged and abandoned change requests. 

## Future work

The data of this study primarily consisted of easy to quantify information. However, as seen in case study 4, raw comment counts may not be sufficient to understand the conversation happening in the comments for a change request. Future work should explore how deferral of work to be completed in a later change can impact the amount of comments. Similarly, more work is needed to understand what is being discussed in change requests with significantly more comments than the average. We hypothesize that unusually high comment counts may include broader architectural or design debates that exceed the scope of the change request being reviewed. 