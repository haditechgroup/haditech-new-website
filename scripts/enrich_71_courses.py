"""
enrich_71_courses.py
Assigns a unique, accurate, programme-specific descriptive paragraph to every single one
of the 71 courses (47 Academic Diplomas + 24 Singapore MOM Safety Courses) in courses.html.
"""
import os
import re
import html

COURSES_HTML = r"c:\Users\Acer\Music\Singapore-Audit-Website-Redesign\courses.html"

UNIQUE_DESCRIPTIONS = {
    # --- 47 ACADEMIC DIPLOMAS ---
    "Higher Diploma in Business Management": (
        "Develops intermediate capabilities in organisational operations, managerial accounting, marketing planning, "
        "and team leadership for supervisors and executives stepping into broader commercial responsibilities."
    ),
    "Higher Diploma in Care Giving": (
        "Prepares learners with intermediate eldercare practices, safe patient mobility handling, chronic condition "
        "monitoring, and compassionate communication tailored for home and community care settings."
    ),
    "Higher Diploma in Civil Engineering": (
        "Builds applied competence in structural analysis, geotechnical principles, construction materials testing, "
        "and civil engineering drawing interpretation for infrastructure and building projects."
    ),
    "Higher Diploma in Computer Science": (
        "Covers algorithmic problem-solving, structured programming, relational database design, and systems "
        "architecture for practitioners entering software engineering and enterprise IT roles."
    ),
    "Higher Diploma in Electrical Engineering": (
        "Focuses on electrical power distribution, three-phase circuits, switchgear protection, and statutory "
        "testing standards for technicians supporting commercial and industrial installations."
    ),
    "Higher Diploma in Facility Management Engineering": (
        "Integrates building engineering maintenance, preventive scheduling, M&E asset reliability, and "
        "contract service oversight for industrial estates and commercial properties."
    ),
    "Higher Diploma in Mechanical and Electrical Engineering": (
        "Combines thermodynamics, fluid mechanics, HVAC building services, and electrical power distribution to "
        "equip learners for integrated M&E coordination in built-environment projects."
    ),
    "Higher Diploma in Mechanical Engineering": (
        "Strengthens analytical and practical grounding in engineering mechanics, manufacturing processes, CAD "
        "interpretation, and rotating plant maintenance across industrial operations."
    ),
    "Advanced Diploma in Admin and Management": (
        "Advances office administration leadership through corporate governance practices, cross-departmental "
        "workflow optimisation, policy documentation, and executive administrative coordination."
    ),
    "Advanced Diploma in Air Conditioning & Maintenance Service": (
        "Provides specialised technical instruction in commercial chiller plant cycles, VRF HVAC diagnostics, "
        "airflow balancing, and energy-efficient preventive servicing for cooling systems."
    ),
    "Advanced Diploma in Caregiving": (
        "Deepens clinical care coordination for elderly and dependent clients, covering dementia support strategies, "
        "vital-sign observation, fall prevention, and family caregiver liaison."
    ),
    "Advanced Diploma in Computer Science Engineering": (
        "Bridges software development and computer hardware systems engineering, exploring operating systems, "
        "network infrastructure, cybersecurity fundamentals, and scalable application deployment."
    ),
    "Advanced Diploma in Electrical and Electronics Engineering": (
        "Combines high-voltage power principles with microcontroller electronics, industrial instrumentation, PLC "
        "automation, and systematic fault diagnostics for manufacturing environments."
    ),
    "Advanced Diploma in Facility Management and M & E Engineering": (
        "Unites strategic property operations with mechanical and electrical plant engineering, emphasising life-cycle "
        "costing, contractor compliance, and sustainable building maintenance."
    ),
    "Advanced Diploma in Health Care Science": (
        "Covers applied human pathophysiology, infection prevention protocols, diagnostic workflow assistance, "
        "and healthcare quality administration supporting allied health teams."
    ),
    "Advanced Diploma in International Hospitality and Tourism Management": (
        "Examines global hotel operations, destination tourism marketing, revenue management, and multicultural "
        "guest service leadership suited to Singapore's international hospitality sector."
    ),
    "Advanced Diploma in Quantity Surveying": (
        "Concentrates on standard methods of measurement, tender pricing, procurement contract administration, "
        "variation valuation, and interim progress claims for construction projects."
    ),
    "Diploma in Civil Engineering": (
        "Introduces foundational surveying practices, construction materials behaviour, basic structural mechanics, "
        "and site quality checks for entry-level civil works personnel."
    ),
    "Diploma in Electrical and Electronics Engineering": (
        "Establishes core competency in DC/AC circuit analysis, analogue and digital electronics, PCB wiring, "
        "and safe multimeter/oscilloscope troubleshooting in technical workshops."
    ),
    "Diploma in Facilities Management": (
        "Covers fundamental building upkeep, housekeeping and security contractor supervision, basic fault "
        "reporting, and workplace health and safety for property support staff."
    ),
    "Postgraduate Diploma in Construction Project Management": (
        "Addresses senior-level EPC contract risk, master programme scheduling, multi-disciplinary stakeholder "
        "governance, and commercial claim resolution for major built-environment developments."
    ),
    "Advanced Diploma in Business Management": (
        "Explores competitive market strategy, corporate finance decisions, human capital planning, and change "
        "management for mid-career professionals aiming for departmental leadership."
    ),
    "Advanced Diploma in International Hospitality and Service Management": (
        "Focuses on service operations excellence, F&B and banquet supervision, customer experience recovery, "
        "and hospitality workforce scheduling across premium service venues."
    ),
    "Advanced Diploma in Management": (
        "Enhances managerial decision-making through operational analytics, organisational behaviour, budgeting "
        "controls, and cross-functional team supervision."
    ),
    "Diploma in Business Management": (
        "Introduces essential business principles including bookkeeping basics, customer service operations, "
        "marketing fundamentals, and workplace communication for aspiring commercial staff."
    ),
    "Diploma in Caregiving": (
        "Trains entry-level care aides in respectful personal hygiene assistance, meal support, safe bed-to-chair "
        "transfers, and daily eldercare companionship practices."
    ),
    "Diploma in Civil Engineering (Construction)": (
        "Focuses specifically on on-site construction methods, reinforced concrete detailing, earthworks inspection, "
        "and construction drawing reading for field site coordinators."
    ),
    "Diploma in Construction Project Management": (
        "Provides foundational skills in work breakdown structures, site progress tracking, subcontractor briefing, "
        "and basic construction quality and safety documentation."
    ),
    "Diploma in Electrical Engineering": (
        "Introduces domestic and light-industrial wiring fundamentals, circuit protection devices, earthing "
        "principles, and essential electrical safety testing procedures."
    ),
    "Diploma in Engineering (Marine)": (
        "Introduces ship hull structures, marine auxiliary piping, basic diesel propulsion awareness, and "
        "shipyard repair safety procedures for entry-level marine technicians."
    ),
    "Higher Diploma in Caregiving": (
        "Equips care practitioners with structured care-plan execution, geriatric rehabilitation assistance, "
        "infection control compliance, and multidisciplinary nursing support coordination."
    ),
    "Higher Diploma in Civil Engineering (Construction)": (
        "Advances practical site supervision for structural works, formwork and falsework verification, concrete "
        "mix quality control, and civil site coordination in construction zones."
    ),
    "Higher Diploma in Construction Project Management": (
        "Develops intermediate competence in critical-path scheduling, subcontractor procurement, project cost "
        "monitoring, and regulatory milestone tracking on active building sites."
    ),
    "Higher Diploma in Engineering (Marine)": (
        "Covers intermediate marine propulsion mechanics, onboard hydraulic and electrical systems, dry-dock "
        "survey preparation, and maritime technical supervision."
    ),
    "Higher Diploma in Facilities Management and (Mechanical and Electrical) Engineering Services": (
        "Connects commercial facilities operations with hands-on M&E building systems oversight, covering fire "
        "protection, sanitary plumbing, BMS monitoring, and statutory maintenance audits."
    ),
    "Higher Diploma in Health Care Science": (
        "Builds core understanding of human anatomy and physiology, clinical medical terminology, patient data "
        "confidentiality, and operational clinic support."
    ),
    "Higher Diploma in Logistics and Supply Chain Management": (
        "Covers end-to-end inventory control, warehouse layout efficiency, freight documentation, procurement "
        "negotiation, and regional distribution workflows aligned with Singapore trade."
    ),
    "Higher Diploma in Mechanical and Electrical Engineering (Energy Efficiency and Management)": (
        "Specialises in building energy auditing, chilled-water optimisation, power factor improvement, and green "
        "building sustainability practices tailored to energy-conscious M&E teams."
    ),
    "Higher Diploma in Software Systems and Application Development": (
        "Focuses on full-stack application design, API integration, modular software testing, and user interface "
        "engineering to deliver maintainable business web applications."
    ),
    "Postgraduate Diploma in Business Management": (
        "Synthesises corporate strategy, global economic analysis, enterprise risk governance, and executive "
        "leadership frameworks for experienced managers and business owners."
    ),
    "Postgraduate Diploma in Management": (
        "Examines advanced organisational strategy, operational transformation, strategic resource allocation, "
        "and executive performance measurement across complex industries."
    ),
    "Advanced Diploma in Civil Engineering": (
        "Explores advanced structural steel and reinforced concrete design principles, slope stability "
        "considerations, and civil infrastructure asset rehabilitation."
    ),
    "Advanced Diploma in Mechanical Engineering": (
        "Covers computer-aided manufacturing principles, pneumatic and hydraulic power systems, vibration diagnostics, "
        "and precision quality engineering for industrial plant supervisors."
    ),
    "Diploma in Computer Engineering": (
        "Introduces microprocessor basics, PC and server assembly, operating system installation, and structured "
        "local-area network cabling and troubleshooting."
    ),
    "Diploma in Hospitality Management": (
        "Provides foundational training in front-office reception standards, housekeeping supervision, food safety "
        "awareness, and professional guest hospitality skills."
    ),
    "Diploma in Mechanical and Electrical (M&E) Engineering": (
        "Introduces fundamental building air-conditioning, water pumping, electrical lighting, and basic "
        "M&E schematic reading for junior building services technicians."
    ),
    "Diploma in Mechanical Engineering": (
        "Builds foundational workshop skills covering engineering measurements, bench fitting, basic machining "
        "processes, and mechanical blueprint reading."
    ),

    # --- 24 SINGAPORE MOM WORKPLACE SAFETY & HEALTH COURSES ---
    "Apply Workplace Safety and Health in Construction Sites (AWSHCS – CSOC)": (
        "Mandatory Singapore MOM safety orientation for manual workers on construction worksites, covering hazard "
        "recognition, correct PPE usage, safe work practices, and emergency response."
    ),
    "Apply Workplace Safety and Health in Process Plant (AWSHPP – OPSOC)": (
        "Essential safety orientation for personnel working inside oil, petrochemical, and chemical process plants, "
        "addressing hazardous substance controls and permit-to-work systems."
    ),
    "Apply Workplace Safety and Health in Shipyard (General Trade) (SSIC GT)": (
        "Industry-specific safety orientation for general trade workers in Singapore shipyards, covering vessel "
        "access, rigging zones, marine housekeeping, and fire prevention."
    ),
    "Apply Workplace Safety and Health in Metal Work (MSOC)": (
        "Equips metalworking factory operators and welders with safe machine-guarding practices, sharp-material "
        "handling techniques, noise protection, and workshop emergency controls."
    ),
    "Perform Work in Confined Space Operation (PWCSO)": (
        "Prepares entrants and standby attendants to work safely inside manholes, tanks, and enclosed spaces, "
        "covering atmospheric gas risks, permit compliance, and emergency duties."
    ),
    "Perform Formwork Activities": (
        "Trains construction workers on safe assembly, bracing, and stripping of timber and system formwork while "
        "preventing falls and material collapse hazards."
    ),
    "Perform Work at Height": (
        "Hands-on worker training in fall hazard identification, full-body harness inspection, proper lanyard "
        "anchorage, and safe ladder or mobile platform operation."
    ),
    "Perform Metal Scaffold Erection (Scaffold Erector)": (
        "Equips scaffold erectors with practical skills in tube-and-coupler and modular metal scaffold assembly, "
        "base-plate levelling, tie-ins, and safe dismantling sequences."
    ),
    "Perform Rigger and Signalman Tasks": (
        "Develops practical rigging and crane-signalling competencies including sling capacity selection, load "
        "balancing, standard hand signals, and lifting exclusion zone control."
    ),
    "Construction Safety Orientation Course – Recertification (Recertification)": (
        "Refresher safety assessment for experienced construction workers renewing their valid MOM Construction "
        "Safety Orientation Course certification every 2 or 4 years."
    ),
    "Shipyard Safety Instruction Course for Workers (GT) – Recertification (Recertification)": (
        "Periodic WSH recertification updating existing general-trade marine workers on current shipyard safety "
        "standards, hazard controls, and safe maritime work rules."
    ),
    "Safety Orientation Course (Metalworking) – Recertification (Recertification)": (
        "Refresher competency assessment enabling metalworking operators to renew their MOM-recognised workshop "
        "safety certification with updated hazard-prevention practices."
    ),
    "Shipyard Safety Instruction Course for Workers (Hot-Work Trade) (Hot-Work Trade)": (
        "Specialised marine trade safety training for welders, cutters, and grinders working in shipyards, focusing "
        "on spark containment, fire watch, and gas cylinder safety."
    ),
    "Shipyard Safety Instruction Course for Workers (Painters Trade) (Painters Trade)": (
        "Targeted shipyard safety course addressing solvent vapour ventilation, respiratory PPE, blasting hazards, "
        "and safe coating application inside confined marine compartments."
    ),
    "Supervise Work in Confined Space Operation": (
        "Trains confined space safety assessors and supervisors to verify atmospheric testing results, approve "
        "entry permits, and oversee emergency rescue readiness."
    ),
    "Supervise Metal Scaffold Erection (Scaffold Supervisor)": (
        "Prepares scaffold supervisors to review erection sequences, verify structural bracing and load limits, "
        "conduct pre-use inspections, and issue safe-for-use tags."
    ),
    "Supervise Workplace Safety and Health for Formwork Construction": (
        "Equips site supervisors and foremen to inspect falsework stability, monitor concrete pour safety, "
        "and enforce statutory WSH controls during formwork operations."
    ),
    "Supervise Safe Lifting Operations (Lifting Supervisor)": (
        "Trains lifting supervisors to coordinate crane positioning, review lifting plans, inspect rigging gear, "
        "and manage rigger-signalman communication during heavy lifts."
    ),
    "Workplace Safety and Health Management in Construction Industry (BCSS)": (
        "Supervisory WSH qualification (WSQ Supervise Construction Work for WSH) enabling foremen and engineers to "
        "conduct site risk assessments and enforce safety compliance."
    ),
    "Workplace Safety and Health Management in Chemical, Process, Pharmaceutical Industries and Laboratories (SWSHPP)": (
        "Supervisory safety management for chemical, pharmaceutical, and laboratory facilities covering hazardous "
        "chemical handling, process risk controls, and plant permit audits."
    ),
    "Manage Work at Height": (
        "Prepares WSH managers and site supervisors to establish Fall Prevention Plans, evaluate elevated-work "
        "risks, and audit fall-arrest systems across worksites."
    ),
    "Operate Forklift (without Class 3 Driving License) (Without Class 3)": (
        "Comprehensive forklift operator safety training for non-Class 3 licence holders covering pre-use checks, "
        "load-centre stability, stacking accuracy, and warehouse manoeuvring."
    ),
    "Operate Forklift (with Class 3 Driving License) (With Class 3)": (
        "Focused forklift operation and safety course tailored for Class 3 licence holders, emphasising warehouse "
        "blind-spot awareness, pallet handling, and stability limits."
    ),
    "Operate Scissor Lift": (
        "Equips mobile elevating work platform operators to inspect scissor lifts, evaluate floor gradient hazards, "
        "verify guardrail safety, and perform emergency lowering."
    ),
}

with open(COURSES_HTML, "r", encoding="utf-8") as f:
    text = f.read()

# Match each course card block and update its data-overview & <p class="course-card-desc">
card_pattern = re.compile(
    r'(<div class="course-card"[^>]*?data-title="([^"]+)"[^>]*?data-overview=")([^"]*)(".*?<p class="course-card-desc">)(.*?)(</p>)',
    re.DOTALL
)

updated = 0
unmatched = []

def repl(m):
    global updated
    prefix, title_raw, old_ov, mid, old_desc, suffix = m.groups()
    title = html.unescape(title_raw).strip()
    new_desc = UNIQUE_DESCRIPTIONS.get(title)
    if not new_desc:
        unmatched.append(title)
        return m.group(0)
    updated += 1
    esc = html.escape(new_desc)
    return prefix + esc + mid + esc + suffix

new_text = card_pattern.sub(repl, text)

with open(COURSES_HTML, "w", encoding="utf-8") as f:
    f.write(new_text)

print(f"Updated {updated} cards. Unmatched: {unmatched}")
descs = re.findall(r'<p class="course-card-desc">(.*?)</p>', new_text, re.DOTALL)
print(f"Total course-card-desc paragraphs: {len(descs)} | Unique paragraphs: {len(set(descs))}")
