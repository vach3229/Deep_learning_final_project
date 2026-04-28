from fpdf import FPDF, XPos, YPos
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "policies")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def make_pdf(filename: str, title: str, sections: list[tuple[str, str]]):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(6)

    for heading, body in sections:
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 9, heading, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 11)
        pdf.multi_cell(0, 7, body)
        pdf.ln(4)

    pdf.output(os.path.join(OUTPUT_DIR, filename))
    print(f"Created: {filename}")


make_pdf(
    "employee_handbook.pdf",
    "Employee Handbook",
    [
        ("1. Welcome & Company Overview",
         "Welcome to Acme Corp. This handbook outlines the policies, procedures, and expectations "
         "for all employees. It is your responsibility to read, understand, and comply with all policies "
         "described herein. This handbook is updated annually."),
        ("2. Work Hours & Attendance",
         "Standard work hours are 9:00 AM to 5:00 PM, Monday through Friday. Employees are expected "
         "to be punctual. Tardiness of more than 15 minutes three times in a month will be subject to "
         "a formal review. Remote work arrangements must be approved by your direct manager."),
        ("3. Vacation & Paid Time Off",
         "Full-time employees accrue 15 days of paid vacation per year during their first three years "
         "of employment, increasing to 20 days per year thereafter. Vacation requests must be submitted "
         "at least two weeks in advance and approved by the employee's manager. Up to 5 unused vacation "
         "days may be rolled over into the following calendar year."),
        ("4. Sick Leave",
         "Employees receive 10 paid sick days per year. Sick leave does not roll over. For absences "
         "longer than three consecutive days, a doctor's note is required. Sick leave may not be used "
         "as vacation time."),
        ("5. Dress Code",
         "Acme Corp maintains a business casual dress code Monday through Thursday. Casual attire is "
         "permitted on Fridays. Clothing with offensive language or imagery is never permitted. "
         "Client-facing employees should dress professionally at all times."),
        ("6. Code of Conduct",
         "All employees are expected to treat colleagues, clients, and partners with respect and "
         "professionalism. Harassment, discrimination, or bullying of any kind will not be tolerated "
         "and may result in immediate termination. Employees should report any violations to HR."),
    ],
)

make_pdf(
    "remote_work_policy.pdf",
    "Remote Work Policy",
    [
        ("1. Eligibility",
         "Remote work is available to full-time employees who have completed at least 90 days of "
         "employment and whose role can be performed remotely without impact to team productivity. "
         "Eligibility is determined by the employee's manager in consultation with HR."),
        ("2. Work Environment Requirements",
         "Remote employees must maintain a dedicated, distraction-free workspace with reliable "
         "internet (minimum 25 Mbps download speed). Employees are responsible for ensuring their "
         "home office meets basic ergonomic and safety standards, including an appropriate desk, "
         "chair, and adequate lighting."),
        ("3. Equipment & Technology",
         "The company will provide a laptop and necessary software licenses. Employees are responsible "
         "for their own internet service. Company equipment must be used only for work purposes and "
         "returned upon separation from the company."),
        ("4. Availability & Communication",
         "Remote employees must be available and responsive during core hours of 10:00 AM to 3:00 PM "
         "in their local time zone. All team meetings must be attended unless prior notice is given. "
         "Employees must respond to messages within two business hours during core hours."),
        ("5. Security Requirements",
         "Employees must connect via the company VPN when accessing internal systems. Work documents "
         "must not be stored on personal devices or personal cloud storage. Any security incidents "
         "must be reported to IT within one hour of discovery."),
        ("6. Performance & Review",
         "Remote employees are subject to the same performance standards as on-site employees. "
         "Managers will conduct quarterly check-ins specifically addressing remote work effectiveness. "
         "Remote work privileges may be revoked if performance declines or policy violations occur."),
    ],
)

make_pdf(
    "safety_policy.pdf",
    "Workplace Health & Safety Policy",
    [
        ("1. Safety Commitment",
         "Acme Corp is committed to maintaining a safe and healthy work environment for all employees, "
         "contractors, and visitors. All employees share responsibility for maintaining workplace safety "
         "and are required to follow all safety procedures."),
        ("2. Reporting Hazards & Incidents",
         "All workplace hazards, near-misses, and injuries must be reported to a supervisor and HR "
         "within 24 hours of occurrence. Incident reports must be completed using the online Safety "
         "Incident Form. Failure to report incidents may result in disciplinary action."),
        ("3. Personal Protective Equipment (PPE)",
         "Employees working in designated safety zones must wear all required PPE including hard hats, "
         "safety goggles, and steel-toed boots. PPE is provided by the company at no cost. Damaged "
         "PPE must be reported and replaced immediately."),
        ("4. Ergonomics",
         "Employees who work at a desk for extended periods should ensure their monitor is at eye level, "
         "their chair supports their lower back, and their keyboard and mouse are at elbow height. "
         "Ergonomic assessments are available upon request from HR. Repetitive strain concerns should "
         "be reported early to avoid long-term injury."),
        ("5. Emergency Procedures",
         "In the event of a fire or evacuation, employees must exit using the nearest stairwell and "
         "assemble at the designated muster point in the parking lot. Do not use elevators during an "
         "emergency. First aid kits are located at each floor's reception area. AED devices are located "
         "on floors 1, 3, and 5."),
        ("6. Substance-Free Workplace",
         "The use, possession, or distribution of alcohol or illegal substances on company premises is "
         "strictly prohibited and will result in immediate termination. Employees taking prescription "
         "medication that may affect their ability to work safely must notify HR."),
    ],
)

make_pdf(
    "benefits_guide.pdf",
    "Employee Benefits Guide",
    [
        ("1. Health Insurance",
         "Acme Corp offers comprehensive medical, dental, and vision coverage through BlueCross. "
         "Full-time employees are eligible after 30 days of employment. The company covers 80% of "
         "the employee premium and 60% of dependent premiums. Open enrollment is held each November."),
        ("2. 401(k) Retirement Plan",
         "Employees are eligible to enroll in the 401(k) plan after 90 days of employment. The "
         "company matches 100% of employee contributions up to 4% of annual salary. Vesting of "
         "company contributions occurs over a three-year period at 33% per year."),
        ("3. Parental Leave",
         "Primary caregivers receive 12 weeks of fully paid parental leave following the birth, "
         "adoption, or foster placement of a child. Secondary caregivers receive 4 weeks of fully "
         "paid leave. Leave must be taken within the first year after the qualifying event."),
        ("4. Professional Development",
         "Each employee receives an annual learning and development budget of $1,500 for courses, "
         "certifications, conferences, or books relevant to their role. Requests must be pre-approved "
         "by the employee's manager. Unused funds do not roll over to the following year."),
        ("5. Employee Assistance Program (EAP)",
         "All employees and their household members have access to the EAP, which provides free "
         "confidential counseling (up to 8 sessions per issue per year), legal consultations, and "
         "financial planning services. The EAP is available 24/7 by calling 1-800-EAP-HELP."),
        ("6. Commuter Benefits",
         "Employees may contribute up to $300 per month pre-tax for transit passes or vanpool costs. "
         "Parking benefits of up to $300 per month pre-tax are also available. Enrollment changes "
         "may be made on the first of any month through the HR portal."),
    ],
)

print("\nAll sample policy PDFs created in the policies/ folder.")
