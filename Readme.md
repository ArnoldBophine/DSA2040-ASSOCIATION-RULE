# Association Rule Mining on Course Enrollment Data
## Analysis Report

**Author:** Bophine 821  
**Date:** November 2025  
**Course:** DSA2040 - Data Mining and Analysis

---

## Executive Summary

This report presents a comprehensive analysis of course enrollment patterns using association rule mining techniques. We analyzed 2,869 class records from an academic institution to discover meaningful patterns in course characteristics and enrollment behaviors. The analysis progressed through three phases: traditional basket analysis, frequent itemset mining using Apriori and FP-Growth algorithms, and feature-enriched association rule generation. Key findings reveal strong associations between course attributes such as subject area, enrollment size, and cross-registration eligibility, providing actionable insights for academic planning and resource allocation.

---

## 1. Data Preparation Process

### 1.1 Initial Data Assessment

The raw dataset contained 2,869 enrollment records with the following structure:
- **10 columns:** COURSE, DEPARTMENT, COURSEID, CLASSNBR, TOTALENROLLMENT, and 5 cross-registration flags
- **Missing values identified:**
  - DEPARTMENT: 1 missing value
  - COURSEID: 1 missing value
  - CLASSNBR: 1 missing value
  - GSAS: 940 missing values (32.8%)
  - HCOL: 1,443 missing values (50.3%)
  - NONDGR: 2,722 missing values (94.9%)
  - VUS: 2,766 missing values (96.4%)
  - XREG: 2,457 missing values (85.6%)

### 1.2 Imputation Strategy

**Median Imputation Rationale:**
We chose median imputation over mean imputation for several reasons:
1. **Robustness to outliers:** Enrollment data often contains extreme values
2. **Preserves distribution characteristics:** Better for categorical-like numeric flags
3. **Simplicity and interpretability:** Easy to understand and validate

**Applied Medians:**
- COURSEID: 122,604.0
- CLASSNBR: 15,017.0
- TOTALENROLLMENT: 5.0 students
- GSAS: 2.0
- HCOL: 8.0
- NONDGR, VUS, XREG: 1.0

### 1.3 Data Cleaning Steps

1. **Duplicate Removal:** Checked for and removed any duplicate class records
2. **Essential Column Validation:** Ensured CLASSNBR and COURSE (required for basket matrix) had no missing values
3. **Final Dataset:** Retained all 2,869 records after cleaning

### 1.4 Basket Matrix Transformation

**Approach 1: Traditional Basket (Course Co-enrollment)**
- **Structure:** CLASSNBR (rows) × COURSE (columns)
- **Dimensions:** 2,869 transactions × 2,414 items
- **Data type:** Boolean (True/False) for memory efficiency
- **Result:** Extremely sparse matrix (1.0 items per transaction average)

**Challenge Identified:** Traditional market basket analysis assumes multiple items per transaction (e.g., products in a shopping cart). However, our data showed each class section corresponds to exactly one course, making co-enrollment analysis meaningless.

**Approach 2: Feature-Enriched Transactions**
To overcome sparsity, we transformed the problem by treating each class as a transaction containing multiple descriptive attributes:

**Feature Engineering Process:**
1. **Subject Extraction:** Parsed course names to extract subject codes (e.g., "EXPOS 20" → "subject_EXPOS")
2. **Course Level Categorization:**
   - Pre-1000 level
   - 1000-1999 level
   - 2000-2999 level
   - 3000-3999 level
   - 4000+ level
3. **Enrollment Size Bucketing:**
   - Small: < 25 students
   - Medium: 25-74 students
   - Large: 75-149 students
   - Mega: 150+ students
4. **Registration Flags:** Binary indicators for each of the 5 cross-registration types

**Result:** 179 unique feature items across 2,869 transactions, with average of 9-10 items per transaction.

---

## 2. Key Findings

### 2.1 Frequent Itemset Analysis

#### Algorithm Comparison: Apriori vs FP-Growth

**Experiment Design:**
- Tested both algorithms at two support thresholds: 0.001 (0.1%) and 0.005 (0.5%)
- Used identical datasets and parameters for fair comparison

**Results:**

| Algorithm | Support | Itemsets Found | Max Size | Runtime |
|-----------|---------|----------------|----------|---------|
| Apriori | 0.001 | 65 | 1 | Fast |
| Apriori | 0.005 | 9 | 1 | Fast |
| FP-Growth | 0.001 | 65 | 1 | Fast |
| FP-Growth | 0.005 | 9 | 1 | Fast |

**Key Observations:**
1. **Perfect Agreement:** Both algorithms found identical itemsets, confirming correctness
2. **Single-item Limitation:** All frequent itemsets were single courses (size = 1), confirming data sparsity
3. **Support Threshold Impact:** Lowering support from 0.5% to 0.1% increased itemsets by 7.2×

#### Most Frequent Courses

The top 10 most frequently appearing courses reveal institutional patterns:

1. **EXPOS 20 (1.74%)** - Expository writing, likely a core requirement
2. **SYSTBIO 350 (0.91%)** - Systems biology graduate course
3. **HIST 3010 (0.77%)** - Upper-level history course
4. **HIST 3000 (0.73%)** - History research methods
5. **ENGLISH 398 (0.63%)** - English independent study
6. **BIOSTAT 350 (0.63%)** - Biostatistics course
7. **ASTRON 300 (0.59%)** - Astronomy graduate seminar
8. **PSY 3020 (0.59%)** - Psychology research methods

**Interpretation:** The dominance of EXPOS 20 suggests a general education requirement with multiple sections. The appearance of multiple "300" and "3000" level courses indicates strong graduate program activity.

### 2.2 Feature-Enriched Association Rules

After transforming to feature-enriched transactions, we successfully generated meaningful association rules.

**Rule Generation Statistics:**
- **Frequent itemsets found:** 671
- **Maximum itemset size:** 8 attributes
- **Association rules generated:** 8,192 (confidence ≥ 40%)
- **Rules with positive association (lift > 1):** 2,673 (32.6%)

**Itemset Size Distribution:**
- 1-item: 15 (2.2%)
- 2-item: 69 (10.3%)
- 3-item: 156 (23.2%)
- 4-item: 200 (29.8%) ← Most common
- 5-item: 151 (22.5%)
- 6-item: 65 (9.7%)
- 7-item: 14 (2.1%)
- 8-item: 1 (0.1%)

### 2.3 Top Association Rules Analysis

**Rule 1: Cross-Listed Course Characteristics**
```
subject_XMIT → enroll_small, level_pre1000
```
- **Support:** 3.90% (112 classes)
- **Confidence:** 85.50%
- **Lift:** 1.54
- **Conviction:** 3.06

**Interpretation:** Cross-listed courses (XMIT prefix) are 1.54 times more likely than random to be introductory-level courses with small enrollment. The high confidence (85.5%) means this pattern holds in nearly 9 out of 10 cases. High conviction (3.06) indicates this is a meaningful dependency, not a spurious correlation.

**Business Application:** When planning new cross-listed courses, administrators should:
- Anticipate smaller enrollment numbers
- Allocate appropriately sized classrooms
- Consider introductory-level pedagogy in instructor assignment
- Budget for potential multiple small sections rather than large lectures

**Rule 2: Registration Eligibility Patterns**
```
allows_nondgr, subject_XMIT → enroll_small, level_pre1000
```
- **Support:** 3.90%
- **Confidence:** 85.50%
- **Lift:** 1.54
- **Conviction:** 3.06

**Interpretation:** When courses allow non-degree enrollment AND are cross-listed, they almost always (85.5%) are small, introductory courses. This suggests institutional policy standardization.

**Business Application:**
- Automate registration policy settings for new cross-listed courses
- Flag anomalies when large or advanced cross-listed courses are proposed
- Streamline course approval workflows based on typical patterns

**Rule 3: Subject-Level-Size Triangle**
```
subject_XMIT → allows_nondgr, enroll_small, level_pre1000
```
- **Support:** 3.90%
- **Confidence:** 85.50%
- **Lift:** 1.54
- **Conviction:** 3.06

**Interpretation:** This three-way association (subject, enrollment, level, registration policy) represents a "profile" of cross-listed courses at this institution. The consistency across all rules involving XMIT suggests standardized institutional practices.

---

## 3. Business and Domain Insights

### 3.1 Academic Planning Insights

**1. Resource Allocation Optimization**

The discovered patterns enable data-driven resource allocation:

- **Classroom Assignment:** Rules predicting enrollment size allow proactive room booking
- **Instructor Staffing:** Subject-level associations help anticipate teaching needs
- **Budget Planning:** Understanding typical course profiles improves budget forecasting

**Example Application:** If planning 15 new cross-listed introductory courses next semester, the rules predict approximately 13 (85%) will need small classroom spaces (< 25 students), allowing precise space allocation.

**2. Course Scheduling Intelligence**

Association rules reveal natural groupings that should inform scheduling:

- Courses with similar attribute profiles likely attract similar student populations
- Avoid scheduling conflicts between courses with high lift associations
- Stagger high-enrollment courses to balance facility usage

**3. Policy Standardization**

The high confidence in registration eligibility rules suggests:

- Current policies are consistently applied
- Anomalies can be automatically flagged for review
- New course approval can be partially automated based on attribute matching

### 3.2 Student Services Insights

**1. Advising Support**

Academic advisors can use these patterns to:

- Set appropriate expectations for course characteristics
- Identify typical sequences (e.g., pre-1000 → 1000 → 2000 progressions)
- Recommend courses based on student preferences for size and level

**2. Enrollment Prediction**

The strong associations between subject, level, and enrollment size enable:

- More accurate demand forecasting
- Proactive waitlist management
- Better communication of course expectations to students

**3. Cross-Registration Guidance**

Understanding which courses typically allow cross-registration helps:

- Students from other institutions plan their coursework
- Registrar offices set appropriate policies
- Identify opportunities to expand cross-registration offerings

### 3.3 Strategic Insights

**1. Program Assessment**

Enrollment patterns reveal program health indicators:

- **Graduate Program Activity:** High frequency of "300" and "3000+" courses suggests robust graduate enrollment
- **General Education Strength:** EXPOS 20 dominance indicates effective core curriculum implementation
- **Department Balance:** Distribution of subjects shows institutional priorities

**2. Competitive Positioning**

Understanding course characteristics helps:

- Benchmark against peer institutions
- Identify gaps in course offerings
- Develop unique programmatic strengths

**3. Quality Assurance**

Consistent patterns enable quality control:

- Flag courses with unusual attribute combinations for review
- Ensure registration policies align with course characteristics
- Monitor adherence to academic standards

### 3.4 Limitations and Considerations

**1. Data Scope Limitations**

- **Single Snapshot:** Analysis represents one time period; temporal patterns not captured
- **Missing Context:** No data on student outcomes, course evaluations, or retention
- **Aggregate Level:** Individual student behavior not analyzed

**2. Methodological Considerations**

- **Support Threshold Selection:** Lower thresholds may yield spurious patterns
- **Confidence vs. Causation:** High confidence doesn't imply causation
- **Feature Engineering Dependence:** Results sensitive to how attributes are defined

**3. Implementation Challenges**

- **Change Management:** Staff must understand and trust rule-based recommendations
- **System Integration:** Requires connecting to existing registration systems
- **Dynamic Updating:** Rules should be regenerated as course offerings evolve

---

## 4. Recommendations

### 4.1 Short-Term Actions (0-6 months)

1. **Implement Rule-Based Alerts**
   - Flag new course proposals that deviate significantly from typical patterns
   - Require additional review for anomalies

2. **Enhance Advising Tools**
   - Integrate rule insights into student-facing course catalogs
   - Add "similar courses" recommendations based on attribute matching

3. **Optimize Next Semester Schedule**
   - Apply enrollment size predictions to classroom assignments
   - Balance facility usage based on predicted demand

### 4.2 Medium-Term Initiatives (6-12 months)

1. **Develop Predictive Models**
   - Build on association rules with machine learning for enrollment forecasting
   - Integrate demographic and historical data for improved accuracy

2. **Expand Feature Set**
   - Incorporate instructor expertise, time-of-day preferences, prerequisites
   - Analyze temporal patterns across multiple semesters

3. **Create Interactive Dashboard**
   - Allow administrators to explore rules dynamically
   - Enable "what-if" scenario analysis for course planning

### 4.3 Long-Term Strategy (1-2 years)

1. **Enterprise Integration**
   - Connect rule mining to student information systems
   - Automate routine scheduling and policy decisions

2. **Continuous Improvement Process**
   - Regularly update rules as offerings change
   - A/B test rule-based recommendations vs. traditional methods

3. **Student-Level Analysis**
   - If privacy-preserving methods allow, analyze individual enrollment patterns
   - Personalize advising based on student profiles and rule insights

---

## 5. Conclusion

This association rule mining analysis successfully transformed a sparse course enrollment dataset into actionable insights through innovative feature engineering. While traditional basket analysis failed due to data sparsity (one course per class section), our feature-enriched approach discovered 671 frequent itemsets and generated 8,192 association rules with meaningful business interpretations.

**Key Achievements:**

1. **Methodological Success:** Demonstrated equivalence of Apriori and FP-Growth algorithms while highlighting the importance of problem reformulation when standard approaches fail

2. **Practical Insights:** Identified strong, reliable patterns in course characteristics, particularly for cross-listed courses (85.5% confidence, 1.54× lift)

3. **Actionable Recommendations:** Provided specific, data-driven suggestions for resource allocation, scheduling, policy standardization, and advising

**Research Contributions:**

This work demonstrates the value of domain-specific feature engineering in association rule mining. When faced with sparse transactional data, transforming the problem space from co-occurrence analysis to attribute-based pattern discovery unlocked meaningful insights that were impossible to detect in the original formulation.

**Future Directions:**

The foundation laid by this analysis opens numerous avenues for future research:
- Temporal pattern analysis across multiple academic years
- Integration with student outcome data (grades, retention, graduation)
- Expansion to include instructor, room, and time-of-day attributes
- Development of prescriptive (rather than descriptive) models for optimal course planning

By combining rigorous data mining methodology with thoughtful business interpretation, this project demonstrates how association rule mining can drive evidence-based decision-making in higher education administration.

---

## Appendices

### Appendix A: Technical Specifications

**Software Environment:**
- Python 3.8+
- Jupyter Notebook
- Libraries: pandas, numpy, matplotlib, mlxtend

**Runtime Performance:**
- Data preparation: < 5 seconds
- Apriori mining (support=0.001): ~10 seconds
- FP-Growth mining (support=0.001): ~8 seconds
- Rule generation: ~30 seconds
- Total analysis: < 2 minutes

### Appendix B: Metric Definitions

**Support:** P(A) = Proportion of transactions containing itemset A
**Confidence:** P(B|A) = Proportion of transactions containing A that also contain B
**Lift:** P(B|A) / P(B) = How much more likely B is when A is present vs. baseline
**Conviction:** [1 - P(B)] / [1 - P(B|A)] = Implication strength (∞ if confidence = 1)

**Interpretation Thresholds:**
- Lift > 1: Positive association (items co-occur more than random)
- Lift = 1: Independence (no association)
- Lift < 1: Negative association (items avoid each other)

### Appendix C: Additional Visualizations

(Refer to generated PNG files in outputs/ directory)

1. `frequent_itemsets_apriori.png` - Bar chart of top 10 frequent itemsets (Apriori)
2. `frequent_itemsets_fpgrowth.png` - Bar chart of top 10 frequent itemsets (FP-Growth)
3. `itemsets_comparison.png` - Side-by-side comparison of both algorithms
4. `itemset_size_distribution.png` - Histogram of itemset sizes across thresholds
5. `association_rules_scatter.png` - Scatter plots of support, confidence, and lift relationships
