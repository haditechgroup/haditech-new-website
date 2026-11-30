import json
import os

# Build consolidated data structure
dataset = {
    "site_metadata": {
        "domain": "https://haditechgroup.com",
        "company_name": "Haditech Pte Ltd",
        "jurisdiction": "Singapore",
        "phone_number": "+65 97301013",
        "whatsapp_contact": "https://wa.me/6597301013",
        "developer": "Vels Infotech",
        "copyright": "© 2026 Haditech Pte Ltd. All rights reserved.",
        "cms": "WordPress",
        "theme": "hotel-hms-suitely",
        "social_links_placeholders": ["Instagram", "Facebook", "YouTube", "LinkedIn"]
    },
    "core_services": [
        {
            "category": "Digital Marketing & Advertising",
            "description": "Digital strategy, SEO, social media marketing, online advertising, brand visibility and lead generation.",
            "sub_services": [
                "Search engine optimisation (SEO)",
                "Social media marketing",
                "Online advertising campaigns",
                "Brand visibility and lead generation"
            ]
        },
        {
            "category": "Business Management Consultancy",
            "description": "Business planning support, process improvement, operational efficiency, business development, and digital transformation guidance.",
            "sub_services": [
                "Business strategy support",
                "Process and workflow improvement",
                "Operational efficiency recommendations",
                "Business development guidance",
                "Digital transformation guidance"
            ]
        },
        {
            "category": "IT & Digital Solutions",
            "description": "Website design and development, digital tools, IT support, and technology solutions tailored to business needs.",
            "sub_services": [
                "Website design and development",
                "Digital business solutions & tools",
                "IT support and technical services",
                "Technology and workflow improvement"
            ]
        },
        {
            "category": "Professional Training",
            "description": "Academic diploma programmes, professional development, and Singapore MOM workplace safety courses.",
            "sub_services": [
                "Diploma & Higher Diploma Academic Courses",
                "MOM Workplace Safety & Health (WSH) Courses",
                "Industry-specific certifications"
            ]
        }
    ],
    "industries_supported": [
        {
            "name": "Small & Medium-Sized Businesses (SMEs)",
            "focus": "Practical digital and operational solutions supporting business development and efficiency."
        },
        {
            "name": "Startups & Entrepreneurs",
            "focus": "Digital foundations and business support for establishing market presence, brand building, and growth."
        },
        {
            "name": "Corporate & Professional Services",
            "focus": "Digital marketing and technology solutions aligned with organizational goals to communicate value and strengthen digital presence."
        },
        {
            "name": "B2B & Trading Businesses",
            "focus": "Digital visibility, business website solutions, and workflow improvement to connect with relevant audiences."
        }
    ],
    "company_profile": {
        "mission": "To provide practical business and digital solutions that support our clients’ growth, operational efficiency and long-term development.",
        "vision": "To be a trusted business partner for organisations seeking to improve their operations, strengthen their digital presence and embrace new business opportunities.",
        "values": [
            {"principle": "Client Focus", "detail": "Understanding business requirements before recommending solutions that align with each client’s objectives."},
            {"principle": "Innovation", "detail": "Exploring relevant digital tools, methods and opportunities that can support business development."},
            {"principle": "Integrity", "detail": "Maintaining clear communication, professional conduct and transparent working relationships."},
            {"principle": "Continuous Improvement", "detail": "Encouraging practical improvements in business processes, operational efficiency and digital capabilities."}
        ],
        "approach_steps": [
            {"step": "01", "title": "Understand Your Objectives", "detail": "Discuss business goals, challenges and priorities to establish a clear understanding."},
            {"step": "02", "title": "Identify Relevant Opportunities", "detail": "Explore suitable digital, business and technology opportunities based on requirements."},
            {"step": "03", "title": "Recommend Appropriate Services", "detail": "Identify relevant services and practical solutions aligned with needs, priorities and resources."}
        ]
    },
    "academic_diploma_courses": [
        {"id": 1, "name": "Higher Diploma in Business Management", "category": "Business & Management"},
        {"id": 2, "name": "Higher Diploma in Care Giving", "category": "Caregiving"},
        {"id": 3, "name": "Higher Diploma in Civil Engineering", "category": "Engineering"},
        {"id": 4, "name": "Higher Diploma in Computer Science", "category": "Computing & IT"},
        {"id": 5, "name": "Higher Diploma in Electrical Engineering", "category": "Engineering"},
        {"id": 6, "name": "Higher Diploma in Facility Management Engineering", "category": "Facilities Management"},
        {"id": 7, "name": "Higher Diploma in Mechanical and Electrical Engineering", "category": "Engineering"},
        {"id": 8, "name": "Higher Diploma in Mechanical Engineering", "category": "Engineering"},
        {"id": 9, "name": "Advanced Diploma in Admin and Management", "category": "Administration"},
        {"id": 10, "name": "Advanced Diploma in Air Conditioning & Maintenance Service", "category": "Technical Services"},
        {"id": 11, "name": "Advanced Diploma in Caregiving", "category": "Caregiving"},
        {"id": 12, "name": "Advanced Diploma in Computer Science Engineering", "category": "Computing & IT"},
        {"id": 13, "name": "Advanced Diploma in Electrical and Electronics Engineering", "category": "Engineering"},
        {"id": 14, "name": "Advanced Diploma in Facility Management and M & E Engineering", "category": "Facilities Management"},
        {"id": 15, "name": "Advanced Diploma in Health Care Science", "category": "Healthcare"},
        {"id": 16, "name": "Advanced Diploma in International Hospitality and Tourism Management", "category": "Hospitality & Tourism"},
        {"id": 17, "name": "Advanced Diploma in Quantity Surveying", "category": "Construction"},
        {"id": 18, "name": "Diploma in Civil Engineering", "category": "Engineering"},
        {"id": 19, "name": "Diploma in Electrical and Electronics Engineering", "category": "Engineering"},
        {"id": 20, "name": "Diploma in Facilities Management", "category": "Facilities Management"},
        {"id": 21, "name": "Postgraduate Diploma in Construction Project Management", "category": "Project Management"},
        {"id": 22, "name": "Advanced Diploma in Business Management", "category": "Business & Management"},
        {"id": 23, "name": "Advanced Diploma in International Hospitality and Service Management", "category": "Hospitality"},
        {"id": 24, "name": "Advanced Diploma in Management", "category": "Management"},
        {"id": 25, "name": "Diploma in Business Management", "category": "Business & Management"},
        {"id": 26, "name": "Diploma in Caregiving", "category": "Caregiving"},
        {"id": 27, "name": "Diploma in Civil Engineering (Construction)", "category": "Construction"},
        {"id": 28, "name": "Diploma in Construction Project Management", "category": "Project Management"},
        {"id": 29, "name": "Diploma in Electrical Engineering", "category": "Engineering"},
        {"id": 30, "name": "Diploma in Engineering (Marine)", "category": "Marine Engineering"},
        {"id": 31, "name": "Higher Diploma in Caregiving", "category": "Caregiving"},
        {"id": 32, "name": "Higher Diploma in Civil Engineering (Construction)", "category": "Construction"},
        {"id": 33, "name": "Higher Diploma in Construction Project Management", "category": "Project Management"},
        {"id": 34, "name": "Higher Diploma in Engineering (Marine)", "category": "Marine Engineering"},
        {"id": 35, "name": "Higher Diploma in Facilities Management and (Mechanical and Electrical) Engineering Services", "category": "Facilities & Engineering"},
        {"id": 36, "name": "Higher Diploma in Health Care Science", "category": "Healthcare"},
        {"id": 37, "name": "Higher Diploma in Logistics and Supply Chain Management", "category": "Logistics"},
        {"id": 38, "name": "Higher Diploma in Mechanical and Electrical Engineering (Energy Efficiency and Management)", "category": "Engineering"},
        {"id": 39, "name": "Higher Diploma in Software Systems and Application Development", "category": "Software & IT"},
        {"id": 40, "name": "Postgraduate Diploma in Business Management", "category": "Business & Management"},
        {"id": 41, "name": "Postgraduate Diploma in Management", "category": "Management"},
        {"id": 42, "name": "Advanced Diploma in Civil Engineering", "category": "Engineering"},
        {"id": 43, "name": "Advanced Diploma in Mechanical Engineering", "category": "Engineering"},
        {"id": 44, "name": "Diploma in Computer Engineering", "category": "Computing & IT"},
        {"id": 45, "name": "Diploma in Hospitality Management", "category": "Hospitality"},
        {"id": 46, "name": "Diploma in Mechanical and Electrical (M&E) Engineering", "category": "Engineering"},
        {"id": 47, "name": "Diploma in Mechanical Engineering", "category": "Engineering"}
    ],
    "mom_safety_courses": [
        {"id": 1, "code": "AWSHCS – CSOC", "name": "Apply Workplace Safety and Health in Construction Sites", "domain": "Construction Safety"},
        {"id": 2, "code": "AWSHPP – OPSOC", "name": "Apply Workplace Safety and Health in Process Plant", "domain": "Process Plant Safety"},
        {"id": 3, "code": "SSIC GT", "name": "Apply Workplace Safety and Health in Shipyard (General Trade)", "domain": "Shipyard Safety"},
        {"id": 4, "code": "MSOC", "name": "Apply Workplace Safety and Health in Metal Work", "domain": "Metalworking Safety"},
        {"id": 5, "code": "PWCSO", "name": "Perform Work in Confined Space Operation", "domain": "Confined Space"},
        {"id": 6, "code": "", "name": "Perform Formwork Activities", "domain": "Construction"},
        {"id": 7, "code": "", "name": "Perform Work at Height", "domain": "Work at Height"},
        {"id": 8, "code": "Scaffold Erector", "name": "Perform Metal Scaffold Erection", "domain": "Scaffolding"},
        {"id": 9, "code": "", "name": "Perform Rigger and Signalman Tasks", "domain": "Lifting Operations"},
        {"id": 10, "code": "Recertification", "name": "Construction Safety Orientation Course – Recertification", "domain": "Recertification"},
        {"id": 11, "code": "Recertification", "name": "Shipyard Safety Instruction Course for Workers (GT) – Recertification", "domain": "Recertification"},
        {"id": 12, "code": "Recertification", "name": "Safety Orientation Course (Metalworking) – Recertification", "domain": "Recertification"},
        {"id": 13, "code": "Hot-Work Trade", "name": "Shipyard Safety Instruction Course for Workers (Hot-Work Trade)", "domain": "Shipyard Safety"},
        {"id": 14, "code": "Painters Trade", "name": "Shipyard Safety Instruction Course for Workers (Painters Trade)", "domain": "Shipyard Safety"},
        {"id": 15, "code": "", "name": "Supervise Work in Confined Space Operation", "domain": "Confined Space"},
        {"id": 16, "code": "Scaffold Supervisor", "name": "Supervise Metal Scaffold Erection", "domain": "Scaffolding"},
        {"id": 17, "code": "", "name": "Supervise Workplace Safety and Health for Formwork Construction", "domain": "Construction Safety"},
        {"id": 18, "code": "Lifting Supervisor", "name": "Supervise Safe Lifting Operations", "domain": "Lifting Operations"},
        {"id": 19, "code": "BCSS", "name": "Workplace Safety and Health Management in Construction Industry", "domain": "Construction Management"},
        {"id": 20, "code": "SWSHPP", "name": "Workplace Safety and Health Management in Chemical, Process, Pharmaceutical Industries and Laboratories", "domain": "Industry Safety"},
        {"id": 21, "code": "", "name": "Manage Work at Height", "domain": "Safety Management"},
        {"id": 22, "code": "Without Class 3", "name": "Operate Forklift (without Class 3 Driving License)", "domain": "Equipment Operation"},
        {"id": 23, "code": "With Class 3", "name": "Operate Forklift (with Class 3 Driving License)", "domain": "Equipment Operation"},
        {"id": 24, "code": "", "name": "Operate Scissor Lift", "domain": "Equipment Operation"}
    ],
    "all_pages": [
        {"title": "Home", "slug": "home", "url": "https://haditechgroup.com/"},
        {"title": "About us", "slug": "sample-page", "url": "https://haditechgroup.com/sample-page/"},
        {"title": "Our Services", "slug": "our-services", "url": "https://haditechgroup.com/our-services/"},
        {"title": "Our Courses / Training Programmes", "slug": "36-2", "url": "https://haditechgroup.com/36-2/"},
        {"title": "Industries & Solutions", "slug": "industries-solutions", "url": "https://haditechgroup.com/industries-solutions/"},
        {"title": "Contact Us", "slug": "contact-us", "url": "https://haditechgroup.com/contact-us/"}
    ]
}

with open("haditech_complete_dataset.json", "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=2, ensure_ascii=False)

print("Saved haditech_complete_dataset.json successfully!")
