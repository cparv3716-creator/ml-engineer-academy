"""Ten inspected tabular and scientific-computing teaching upgrades."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'data-tools-filtering-sorting-loc-and-iloc':profile(
 'An index label is an address; a row position is its current place in a queue. Sorting the queue does not automatically rename the addresses.',
 'loc asks for labels while iloc asks for positions. The two comparisons create separate Boolean Series, then & combines corresponding truth values. Parentheses make the intended comparison boundaries explicit. Sorting by score and ID supplies a deterministic tie rule rather than relying on accidental input order.',
 'Labels 10,20,30 hold scores 70,90,80 and minutes 10,40,20. The score mask is False,True,True; the duration mask is True,False,True. Their conjunction retains only label 30. loc[10:20] includes labels 10 and 20, whereas iloc[0:1] includes only position zero.',
 'Sort descending by score and predict loc[20] versus iloc[0]. Hint 1: labels survive sorting. Hint 2: the highest score is ninety. Worked solution: both happen to select the ninety row in this fixture, for different reasons. After sorting ascending, loc[20] still selects ninety but iloc[0] selects seventy. Use this counterexample to demonstrate that label and position are not interchangeable.',
 'Python and/or expects single truth values and is unsuitable for these vector conditions. Use parenthesized &/| and one loc assignment. Resetting index labels does not repair a broken business key.',
 'Why is only label 30 retained by the combined filter?',['It alone has score at least eighty AND duration below thirty.','It has the smallest index.','Sorting resets all masks.'],0,'Label 20 passes the score condition but fails the duration condition; label 10 fails the score condition.'),
'data-tools-missing-values-and-duplicates':profile(
 'An absent measurement and a repeated record are separate data-quality questions. Cleaning must preserve valid zero values while making each exclusion policy visible.',
 'isna tests absence; duplicated tests identity under chosen columns and keep rules. The first duplicate occurrence stays unmarked by default, while keep=False marks every group member. fillna changes the values being analyzed. A model’s imputation statistic must be learned only from its training boundary.',
 'The four rows are a:0, b:missing, b:missing, c:20. Missing count is two; full-row duplicate count is one. Deduplication leaves three rows, then dropping missing durations leaves a and c. Their durations are zero and twenty. In the independent imputation example, training median (2+4)/2 is three, so test becomes [100,3].',
 'Reverse the missing-value and duplicate operations and report each stage’s count. Hint 1: identify which rows each operation removes. Hint 2: compare intermediate counts as well as final data. Worked solution: dropping missing first leaves two rows with no duplicates; deduplicating first leaves three rows with one missing. Final values match here, but stage reports answer different questions.',
 'Do not use value==NaN as a missingness detector or filter values by truthiness to remove missing entries. Keeping the first conflicting ID without a policy can discard genuine disagreement.',
 'Why is the zero-duration row retained?',['Zero is an observed value, distinct from missing.','dropna removes only negative values.','All duplicate rows have zero duration.'],0,'The explicit missingness rule excludes absent observations, not valid numeric zero.'),
'data-tools-groupby-apply-and-transform':profile(
 'Aggregation makes one summary per group; transform attaches a group fact to each original row. Think of a group-average lookup copied back onto its member rows.',
 'groupby identifies membership by keys. agg reduces each group to its summary; transform returns the original row alignment. Subtracting a transformed mean creates within-group deviations. apply allows flexible results but is unnecessary for ordinary built-in reductions and may yield a different index.',
 'Group A contains two and four, so its mean is three; B contains ten, so its mean is ten. Aggregation produces two groups; transform produces three aligned values [3,3,10]. Subtracting yields [-1,1,0]. In the share exercise, totals [4,4,2] produce [0.25,0.75,1].',
 'Add a zero-total group and design the share policy. Hint 1: division by zero has no ordinary share interpretation. Hint 2: preserve row alignment. Worked solution: compute totals with transform, check totals==0, and either raise an explicit error or return missing shares for those rows. Do not silently assert every group sums to one when a group has total zero.',
 'Assigning a two-row aggregate directly to a three-row frame aligns index labels, not group membership automatically. Missing group keys also require a deliberate dropna policy. Training features based on full-data group averages can leak held-out information.',
 'How many entries does transform("mean") return for the example’s three rows?',['Two, one per group.','Three, one per input row.','One overall mean.'],1,'Transform preserves row alignment and repeats each group mean for its members.'),
'data-tools-merge-join-and-concat':profile(
 'A join is a controlled matching process, not a side-by-side paste. One left key matching two right records creates two output matches for each left occurrence.',
 'many_to_one validates that the right key is unique while allowing repeated left keys. The indicator records match provenance. A left join preserves unmatched left records but can still multiply matched rows. concat stacks or aligns objects; it does not establish a relational key contract.',
 'Two A sessions match mentor M1 and the B session matches M2, giving three rows. If the right table has two A mentors, each A session matches both: four inner-join rows. A left join adds unmatched B, yielding five. Row multiplication follows key multiplicities, not an implementation bug.',
 'Remove B from the right table and identify unmatched sessions. Hint 1: retain a left join. Hint 2: inspect indicator value left_only. Worked solution: only s3 is unmatched; s1 and s2 retain their A mentor. Enforce many_to_one so duplicate dimension keys fail rather than multiplying records unnoticed.',
 'Pandas can match null keys to null keys; ordinary SQL equality does not treat NULL=NULL as true. Specify the missing-key policy before comparing implementations. Sorting cannot repair an incorrectly matched join.',
 'Why does the duplicated-A inner join produce four rows?',['Two left A rows each match two right A rows.','The B row is duplicated four times.','concat automatically sorts mentors.'],0,'For a shared key, the equality join forms every left-right matching pair: two times two is four.'),
'data-tools-pivot-tables-and-datetime-operations':profile(
 'A pivot lays observations into a grid. If several observations land in one cell, you must decide how to summarize them. A timestamp’s calendar date also depends on the reporting timezone.',
 'pivot requires unique coordinate pairs. pivot_table resolves repeats through its explicit aggregation. Coercing bad timestamps produces NaT, which must be counted. tz_convert changes representation of an already-known instant; it does not move that instant forward in real time.',
 'A/Mon contains ten and twenty, so sum aggregation gives thirty. A/Tue has no observation and stays missing, distinct from a measured zero. The valid timestamp 23:30 UTC on January first becomes 05:00 on January second in Asia/Kolkata; the other timestamp is invalid. Daily values one and two sum to three, then the next day has four.',
 'Change the pivot aggregator from sum to mean. Hint 1: there are two A/Mon observations. Hint 2: divide thirty by two. Worked solution: A/Mon becomes fifteen; A/Tue stays missing. Separately count one invalid timestamp before excluding its row: the remaining same-day values two and three sum to five, and the invalid ninety-nine must be reported as rejected.',
 'Filling absent grid cells with zero changes interpretation. Do not confuse localizing a naive clock reading with converting an aware instant. Choose UTC-day or local-calendar-day boundaries before grouping.',
 'Why does plain pivot fail on the teaching table?',['A/Mon has two observations and no aggregation rule.','Dates must always be integers.','Every pivot requires a paid database.'],0,'The coordinate pair is duplicated; pivot_table can aggregate it under an explicit rule.'),
'data-tools-memory-optimization':profile(
 'Memory optimization changes representation while trying to preserve meaning. A smaller container is useful only if its range, precision and missingness still fit the task.',
 'Categories store codes plus a dictionary, helping repeated labels but not guaranteeing savings for unique labels. Numeric downcasting narrows storage subject to representable values. Float32 can lose distinctions that float64 retains. deep memory estimates are not a full measurement of process memory or temporary allocations.',
 'The label fixture repeats only two category names across two thousand rows. Count values remain one and two after integer downcasting. Signed int8 accepts -128 through 127; the boundary fixture therefore marks [-128,127,200] as [True,True,False]. The small float fixture loses the original 1.00000001 distinction when converted to float32.',
 'Validate a proposed int8 conversion before casting. Hint 1: obtain np.iinfo(np.int8). Hint 2: compare BOTH lower and upper bounds. Worked solution: reject the fixture as a whole if any value is outside [-128,127], or retain only the explicitly selected fitting rows and report exclusions. Casting is not a substitute for this range policy.',
 'Do not publish a universal byte count from this environment. Measure the same data before and after, verify semantic invariants, and distinguish managed-column memory from full process memory.',
 'Which value does signed int8 fail to represent in this fixture?',['-128','127','200'],2,'Its inclusive range ends at 127, so two hundred requires a wider representation.'),
'data-tools-matplotlib':profile(
 'A figure is a canvas and an Axes is a plotting region. Each plotted artist carries data and styling; examining it is more precise than assuming an image means what you intended.',
 'subplots returns explicit figure and axis objects. plot connects data in supplied order; scatter represents paired observations without a trajectory claim. Histograms count values in bins. Agg renders without a GUI, and saving to a buffer verifies export without opening a browser.',
 'The line connects (1,2),(2,4),(3,3), so it rises then falls. Histogram values [1,1,2,3] with half-integer edges occupy bins with counts [2,1,1]. Their count sum is four. A PNG signature confirms an image was serialized, not that every visual choice is truthful.',
 'Predict a histogram after adding another value two. Hint 1: locate two between edges 1.5 and 2.5. Hint 2: increase only that bin. Worked solution: counts become [2,2,1]. Label the axis as observation count and retain the exact bin edges so readers can reconstruct the aggregation.',
 'A line through unsorted time coordinates implies an unintended trajectory. Avoid truncating a bar baseline to exaggerate differences. Close figures in repeated jobs; a saved file alone does not establish visual accessibility or correctness.',
 'Which plot avoids implying connections between independent paired observations?',['scatter','A line in arbitrary input order','A histogram of only x'],0,'Scatter shows paired positions without connecting successive observations into a path.'),
'data-tools-seaborn':profile(
 'A plotting function may calculate a statistic before drawing anything. Decide whether you want observations, counts or means before choosing the chart.',
 'barplot with estimator="mean" aggregates the y values by category. errorbar=None omits interval estimation rather than proving zero uncertainty. countplot counts input rows, not distinct people. scatterplot exposes paired row values and can reveal variation hidden by group averages.',
 'Scores [2,4] in A average to three; B has score eight, so mean bars have heights [3,8]. The independent countplot uses categories [A,A,B] and heights [2,1]. The two plots have different y meanings even though their x categories match.',
 'Add score six to group A. Hint 1: compare the new mean and count separately. Hint 2: A’s sum becomes twelve over three rows. Worked solution: mean four, count three. A countplot should show three, while the mean barplot should show four. State that these are observations, not necessarily independent people.',
 'Do not interpret default error bars as causal evidence or independence checks. Repeated sessions from the same person affect uncertainty assumptions. An attractive statistical plot still needs its unit of analysis explained.',
 'What does the A bar of height three represent in the mean-bar example?',['Three A observations.','The average of scores two and four.','A ninety-five-percent accuracy claim.'],1,'Its estimator is explicitly mean; the count of A observations is two.'),
'data-tools-plotly':profile(
 'A Plotly figure is structured trace and layout data that a compatible renderer can display. Constructing that data is different from proving browser interaction works.',
 'Express splits the scatter’s color groups into separate traces. Each trace stores its own x/y coordinates. graph_objects exposes trace construction directly. A self-contained HTML export embeds the runtime; JSON/HTML assertions verify serialization but cannot certify hover, keyboard navigation or browser execution.',
 'The three rows split into trace A with two points and trace B with one point, so len(fig.data)=2 while the total points remain three. Sorting the independent line fixture yields x=[1,2,3], y=[2,4,7]; lines then connect chronological positions rather than arbitrary input order.',
 'Predict trace count after relabeling all rows A. Hint 1: traces follow groups in this Express call. Hint 2: point count is independent of group count. Worked solution: one trace with three points. Inspect exported hover fields before sharing; hiding a column from the axes does not ensure it is absent from figure data.',
 'Do not claim that a successful to_html call proves the course runner renders it. Static export also needs a renderer dependency. Browser interaction verification remains a separate pending step in this branch.',
 'Why can two traces contain three observations?',['Each color group becomes a trace containing its member rows.','One observation was deleted.','A trace is always a single point.'],0,'The grouping partitions points across traces; trace count and observation count are different dimensions.'),
'data-tools-scipy':profile(
 'A numerical solver is a precise search under assumptions. Its termination tolerance describes computation, not uncertainty in the phenomenon that supplied the function.',
 'brentq uses a sign-changing bracket for a continuous function. Substituting the returned root checks its defining equation. quad estimates a definite integral and numerical error; this is not a confidence interval for sampled data. Compare routines against an exact small fixture before using them on harder functions.',
 'For f(x)=x squared minus two, f(0)=-2 and f(2)=2, enclosing a positive root near 1.41421356. For x squared plus one, both endpoint values at -1 and one are two, and no real zero exists. The exact area under x squared from zero to one is one-third; the standard-normal CDF at zero is one-half by symmetry.',
 'Solve x cubed equals eight. Hint 1: define f(x)=x**3-8. Hint 2: f(0)=-8 and f(3)=19. Worked solution: bracket [0,3], root two, residual zero in exact arithmetic. Check approximate residual with a numerical tolerance. A bracket sign change without continuity can instead surround a discontinuity, so do not omit that assumption.',
 'Tightening a solver tolerance cannot remove input measurement error. A numerical quadrature error estimate is not a statistical interval. Report the defining function, domain and residual with the solver result.',
 'Why is x squared plus one rejected by the demonstrated real-root bracket?',['There is no sign change and this function has no real root.','Every negative endpoint is illegal.','brentq only solves linear equations.'],0,'The function stays positive for every real x; the sign-changing continuous-bracket assumptions are not met.')
}

MATH={
'data-tools-groupby-apply-and-transform':[
 (r'\bar x_A=(2+4)/2=3,\quad\bar x_B=10/1=10','Define each group mean by the sum over that group divided by its observation count.'),
 (r't=(3,3,10)^T','Transform maps the appropriate group mean back to each original row; t is the aligned mean vector.'),
 (r'x-t=(2,4,10)^T-(3,3,10)^T=(-1,1,0)^T','Subtract aligned means to obtain within-group deviations.'),
 (r'\sum_{i\in A}(x_i-\bar x_A)=-1+1=0','The deviations sum to zero within group A; this check is about these rows, not held-out model features.')],
'data-tools-merge-join-and-concat':[
 (r'N_{\mathrm{inner}}=\sum_{k\in K}L_kR_k','K is the set of matched nonmissing keys; L_k and R_k count left and right occurrences. Every matching pair contributes one row.'),
 (r'L_A=2,\quad R_A=2,\quad N_{\mathrm{inner}}=2\cdot2=4','The duplicated-right fixture has only A matches, producing four matched pairs.'),
 (r'N_{\mathrm{left}}=4+1=5','The unmatched B left row is retained once in the left join. This calculation assumes the stated nonmissing keys.')],
'data-tools-scipy':[
 (r'f(x)=x^2-2,\quad f(0)=-2,\quad f(2)=2','Define the continuous function and evaluate the bracket endpoints with opposite signs.'),
 (r'f(r)=0\Longrightarrow r^2=2','A root r must satisfy the original equation, not merely the solver stopping rule.'),
 (r'r=\sqrt2\approx1.41421356','The bracket contains the positive root; the negative root lies outside it.'),
 (r'\int_0^1x^2\,dx=[x^3/3]_0^1=1/3','For the independent quadrature example, use the power-rule antiderivative and subtract endpoint values. The numerical method approximates this known area.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        augment(lid,activity,stage='pandas-science-10')
