---
title: Health, welfare and veterinary records
order: 50
---

The K9 Health module records vet visits, weights, vaccinations and medical leave, and keeps the health fields on the K9 Profile current. References: [K9 Medical Record](../reference/k9-medical-record.md), [K9 Weight Log](../reference/k9-weight-log.md), [K9 Medical Leave](../reference/k9-medical-leave.md), [K9 Vaccine Type](../reference/k9-vaccine-type.md), [Veterinary Provider](../reference/veterinary-provider.md).

## 1. Prepare the masters

| Master | What to enter |
|--------|---------------|
| Veterinary Provider | Provider Name (the document name), Provider Type (Veterinary Clinic, Animal Hospital, Emergency Vet, Mobile Vet, Specialist), license, Is Approved (default on), Is Emergency, address, phones, email, geolocation, specialties |
| K9 Vaccine Type | Vaccine Name (document name), Vaccine Code, Category (Core, Non-Core, Required by Law), Validity (months, default 12), Reminder Days Before (default 30). Five types are shipped |
| ERPNext Items | Medications and billable services used in the medication and cost tables of a Medical Record |

![Vaccine types](../images/health-welfare-and-veterinary-records-05-vaccine-type-list.png)

![Veterinary providers](../images/health-welfare-and-veterinary-records-06-veterinary-provider-list.png)

## 2. Record a vet visit

Open **K9 Health** > **K9 Medical Record** > **New**. Name series `MED-.YYYY.-.#####`.

Required: **K9 Profile**, **Visit Date** (default today), **Veterinary Provider**, **Visit Type** (Routine Checkup, Vaccination, Illness, Injury, Emergency, Surgery, Follow-up, Other). Optional vitals and findings: Reason for Visit, Temperature, Weight (kg), Heart Rate, Respiratory Rate, Body Condition Score, Chief Complaint, Diagnosis, Treatment Notes, Follow-up Date, Attending Veterinarian, a **Medications** table (Item, Dosage, Frequency, Duration, Notes) and a **Cost Items** table (Item, Quantity, Rate, Amount, Description).

![Medical record form](../images/health-welfare-and-veterinary-records-02-medical-record-form.png)

On save, **Total Cost** is set to the sum of the Cost Items amounts. On submit the controller updates the profile:

- Last Vet Visit = the Visit Date;
- Current Weight = the record's weight when entered;
- Illness, Injury or Emergency sets Health Status to **Treatment** and Health Alert Level to **High**; a Routine Checkup sets Healthy and None.

The record's **Create Vaccination Record** button on the form is provided by the client script.

![Medical record list](../images/health-welfare-and-veterinary-records-01-medical-record-list.png)

## 3. Weigh the dog

Open **K9 Weight Log** > **New**. Name series `WGHT-.YYYY.-.#####`. Required: K9 Profile, Log Date, Weight (kg). Optional: Body Condition Score, Notes; Recorded By defaults to the user.

On save the log finds the previous non-cancelled log for the dog and fills **Previous Weight**, **Weight Change (kg)** and **Weight Change (%)** (zeros for the first log). On submit the profile's Current Weight is updated and, when a body condition score was entered, the profile's Weight Status is set: score below 4 Underweight, above 6 Overweight, otherwise Normal; if the weight changed by more than 5 percent either way the status becomes **Alert**.

![Weight log form](../images/health-welfare-and-veterinary-records-04-weight-log-form.png)

![Weight log list](../images/health-welfare-and-veterinary-records-03-weight-log-list.png)

Sample from the sandbox: three monthly weighings of 31.8, 32.2 and 31.0 kg produced a final Weight Status of Normal.

## 4. Medical leave

Open **K9 Medical Leave** > **New** (`MLV-.YYYY.-.#####`). Required: K9 Profile, From Date, Reason. Optional: To Date, Diagnosis, Veterinary Provider, Return Condition (Full Duty, Light Duty, Retired, Further Evaluation; shown once To Date is set) and Notes.

On submit the dog's status becomes **Medical Leave**, which blocks new deployments ([Deployments](deployments-and-readiness.md)). The **K9 Medical Leave Workflow** has states Pending (draft), Approved, Active, Completed and Cancelled; Approve and Cancel are performed by K9 Veterinarian or K9 Unit Commander and Complete by K9 Veterinarian. The form also has a **Set Active Diet Plan** button.

![New medical leave form](../images/health-welfare-and-veterinary-records-07-medical-leave-new.png)

Returning the dog to duty is not automatic on the sandbox: the daily job `update_medical_leave_status` queries `end_date` and `status` columns that K9 Medical Leave does not have (its date fields are `from_date` and `to_date`) and fails with `(1054, "Unknown column 'end_date' in 'SELECT'")`, recorded in the Error Log. Set the profile status back to Active by hand, with a reason, when the leave ends.

On the sandbox the leave document could not be created through the API because the workflow's Approve transition stores its roles as one string, `K9 Veterinarian,K9 Unit Commander`, and Frappe reported `Could not find Row #1: Role: K9 Veterinarian,K9 Unit Commander`. Splitting that into two transition rows fixes it.

## 5. Scheduled health jobs

| Job | When | Behaviour |
|-----|------|-----------|
| `send_vaccination_reminders` | Daily 07:00 | Creates a Notification Log for Active dogs whose Next Vaccination Due is within 7 days |
| `analyze_weight_trends` | Weekly, Monday 06:00 | Intended to alert when a dog's weight varies by more than 2 kg in 7 days; on the sandbox it fails with `Unknown column 'date' in 'WHERE'` because the weight log date field is `log_date` |
| `update_medical_leave_status` | Daily 01:00 | See above |

The notifications **K9 Vaccination Due** (to K9 Veterinarian and the current handler, 7 days before) and **K9 Weight Alert** (new Weight Log, to K9 Veterinarian and the owner) exist as fixtures.

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| Health Status stays Treatment | The profile is only reset by a later submitted Routine Checkup record |
| Weight change shows 0 | First log for the dog, or the previous log has no weight |
| Vet cannot select provider | The Veterinary Provider has not been created yet |
