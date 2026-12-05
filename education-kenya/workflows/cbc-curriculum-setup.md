---
title: CBC curriculum setup
order: 10
---

This workflow sets up the Competency Based Curriculum (CBC) structure that every other part of Education Kenya hangs from: the 2-6-3-3 levels, the learning areas, strands, sub-strands and outcomes, and the link from each Program and Course to them. The Academic Admin does it once at the start and revisits it when the school adds a programme or a subject.

## Goal

Every Program has its CBC Level, every Course has its Learning Area, and every Topic can be placed under a strand and sub-strand of its level. Students then pick up their CBC Level when you choose a Program, and reports can group by level.

## Before you start

| Need | Detail |
|---|---|
| Role | **Academic Admin** (creates and edits learning areas, strands, sub-strands and outcomes) or **System Manager** (the only role that can also edit CBC Levels). **Instructor** can read the curriculum. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Programs | The Education **Program** records for your classes, for example Grade 4 or Grade 7. |
| Seed data | Installation seeds 14 CBC Levels and 50 Learning Areas. See [Fixtures and seed data](../administration/fixtures-and-seed-data.md). |

## Steps

### 1. Review the seeded levels

Open **Education → Kenya CBC Curriculum → CBC Level**. The list shows the 14 levels of the 2-6-3-3 structure, in the order given by **Sequence Order**.

![CBC Level list showing the 14 seeded levels](../images/cbc-curriculum-setup-01-levels-list.png)

| Sector | Levels | Transition level |
|---|---|---|
| Pre-Primary | PP1, PP2 | None |
| Primary | Grade 1 to Grade 6 | Grade 6 (KPSEA) |
| Junior Secondary | Grade 7 to Grade 9 | Grade 9 (KJSEA) |
| Senior Secondary | Grade 10 to Grade 12 | Grade 12 (KACSE) |

You normally leave levels alone. Open one only to see its **MoE Level Code** or, for a transition level, its national examination. See [CBC Level](../reference/cbc-level.md).

### 2. Review the learning areas

Open **CBC Learning Area**. The 50 seeded areas are marked **Is Standard Fixture**. Each lists the levels it applies to in **Applicable CBC Levels**.

![CBC Learning Area list](../images/cbc-curriculum-setup-02-learning-areas-list.png)

To add a school-specific area, choose **Add CBC Learning Area**. Enter a **Learning Area Code** and **Learning Area Name**, choose a **Category**, tick **Is Core** and **Is Examinable** as appropriate, and add the levels in **Applicable CBC Levels**. Save. See [CBC curriculum DocTypes](../reference/cbc-curriculum.md).

![A Learning Area form](../images/cbc-curriculum-01-learning-area-form.png)

### 3. Add strands, sub-strands and outcomes

Installation seeds no strands, sub-strands or outcomes. Add the ones your scheme of work will use.

1. Open **CBC Strand** and choose **Add CBC Strand**. Enter a **Strand Code** and **Strand Name**, pick the **Learning Area** and the **CBC Level**, and save.
2. Open **CBC Sub Strand**, enter a **Sub-Strand Code** and **Sub-Strand Name**, pick the **Strand**, and optionally fill **Suggested Learning Activities** and **Assessment Criteria**.
3. Open **CBC Learning Outcome**, enter an **Outcome Code** and **Outcome Description**, pick the **Sub-Strand**, and optionally add suggested resources, a suggested assessment method and the **Performance Level Indicators** table (one row per PL1 to PL4 descriptor).

![CBC Strand list](../images/cbc-curriculum-setup-03-strands-list.png)

![A Strand form](../images/cbc-curriculum-02-strand-form.png)

![A Sub-Strand form](../images/cbc-curriculum-03-sub-strand-form.png)

![A Learning Outcome form with its performance level indicators](../images/cbc-curriculum-04-outcome-form.png)

### 4. Link each Program to a CBC Level

Open each **Program** (**Education → Program**) and set the **CBC Level** field, then save. When you later choose that Program on a Student whose CBC Level is blank, the Student form fills in the level for you. A submitted Program Enrollment also uses it to record a [Student Transition](student-transitions.md).

![A Program form showing the CBC Level field](../images/cbc-curriculum-setup-04-program-form.png)

### 5. Link each Course to a Learning Area

Open a **Course** and set **CBC Learning Area**. The link is a record of which learning area the course delivers; you can filter Course lists and build your own reports on it.

![A Course form showing the CBC Learning Area field](../images/cbc-curriculum-setup-05-course-form.png)

### 6. Place Topics under the curriculum

On a **Topic**, the **CBC Curriculum** section has **CBC Level**, **CBC Strand** and **CBC Sub-Strand**. The strand picker lists only strands of the chosen level and the sub-strand picker only sub-strands of the chosen strand. Saving checks the same thing:

| Message | Cause |
|---|---|
| `Strand {0} is not in the level {1}.` | The strand belongs to a different level from the one on the Topic. |
| `Sub-strand {0} is not under the strand {1}.` | The sub-strand belongs to a different strand. |

### 7. Tag Assessment Plans

On an **Assessment Plan**, the **CBC Curriculum** section holds **CBC Level**, **CBC Learning Area**, **CBC Strand**, **CBC Sub-Strand** and **Assessment Method** (Observation, Oral/Aural, Written, Practical, Project, Portfolio). See [Assessment and performance levels](assessment-and-performance-levels.md).

## Result

Programs, Courses, Topics and Assessment Plans all carry CBC Level and learning area data, which you can filter and report on. Dashboard charts such as **CBC Students by Level** (see [Dashboard cards and charts](../reports/dashboard-cards-and-charts.md)) read the level on each Student.

## Related

- [CBC Level](../reference/cbc-level.md)
- [CBC curriculum DocTypes](../reference/cbc-curriculum.md)
- [Custom fields added to stock DocTypes](../reference/custom-fields.md)
- [Scheme, lesson and exam planning](scheme-lesson-and-exam-planning.md)
