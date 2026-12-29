# Respond to reviewers point by point as an author

Use after receiving a decision letter or reviews. Distinguish a reply from a referee report or a pre-submission exercise. Keep confidential manuscripts and comments within the authorized environment.

## Establish what can change

Check the editorial decision, reply limits and manuscript version. If revisions are allowed, separate completed changes, proposed changes, unchanged passages and missing evidence. Write “We have revised …” only after checking the revision. In a rebuttal-only round, cite the submission and discuss existing evidence and limitations within the rules. Avoid unauthorized commitments to new experiments. Without the manuscript, break down comments and keep verification tasks on a separate list.

Preserve numbering and intent for the editor and each reviewer. Split compound requests such as a table and a proof into R1.2a and R1.2b. Track the challenged claim, evidence, decision and original and revised locations. Reuse evidence while answering each reviewer directly. Resolve conflicts using editorial directions first, then look for shared aims. For mutually exclusive requests without guidance, explain both consequences and the recommended choice to the editor. Leave the decision open.

When a reviewer misunderstands, check for an unstated premise. If evidence was already present, point to its original location and identify the clarifying sentence. Give existing results their original status.

## One dataset and three replies

In this fictional numerical example, the revision has been checked. R1.2 requests a table of mesh errors and proof of second-order convergence. R2.1 asks to remove the long table from the main text. The editor permits appendices. The submitted §4 states “The scheme is second-order accurate on arbitrary meshes.”

For the same smooth case, final time and discrete L² norm, successive halvings of uniform mesh spacing give errors of 0.032, 0.008 and 0.002. Both values of log₂(coarse error / fine error) equal 2. “We have addressed both concerns and confirmed second-order convergence” omits the table location and overgeneralizes the observations.

**R1.2a · Supply the table**

> We moved the full error table to Appendix A (Table A1, p. 12) to keep the main text concise. The table now reports the discrete L² errors of 0.032, 0.008 and 0.002 for mesh spacings of 1/16, 1/32 and 1/64, respectively.

**R1.2b · Explain why the requested proof is unavailable**

> These measurements do not establish an error bound on arbitrary meshes. We have removed that claim. Section 4 (p. 7, lines 181–183) now reads, “For this smooth test case, the discrete L² error fell by a factor of four at each of two successive halvings of the uniform mesh spacing (Table A1).”

**R2.1 · Remove the long table from the main text**

> We replaced the table in Section 4 with a one-sentence summary (p. 7, lines 181–183). We retained the individual errors in Table A1 so readers can check both refinement steps.

If only rebuttal is allowed and the submission already includes the data, write “The errors in the submitted table support an observed order of two for this case. Our wording in Section 4 overstates what the test establishes.” If a general proof is essential to the central contribution, flag that requirement as unresolved even after narrowing the claim.

## Check each reply before delivery

Trace every comment to a reply and from there to the same manuscript version. Specify whether pages and lines refer to clean or tracked copy. Recheck after typesetting. For unstable pagination use section names, table numbers and short searchable quotations. Check the abstract, conclusions, captions and appendices for obsolete claims. Include only verified statements in the letter. Give the author a separate task list.

Adapted from [reviewer-response-rebuttal SKILL.md](https://github.com/maydengximin-sketch/reviewer-response-rebuttal-skill/blob/cb64f25d6c63f0c2efe8da6c903960ceb465ac8a/SKILL.md) (MIT). Retains point numbering, revision locations and conflict explanations. Rebuttal boundaries, numerical examples and cross-checks are original.

License and attribution · [maydengximin-sketch · MIT](../THIRD_PARTY_LICENSES/maydengximin-sketch--reviewer-response-rebuttal-skill.txt)
