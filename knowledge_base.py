"""Knowledge base of the Career Guidance Expert System.

300 assertions = 210 input facts + 40 derived profiles + 50 career conclusions
100 rules      = 40 profile rules + 50 career rules + 10 evidence-boost rules
"""
from typing import NamedTuple
from careers_info import CAREERS

# ---------------------------------------------------------------------------
# 1. INPUT ASSERTIONS (210)   line format:  slug | label | extra keywords (;)
# ---------------------------------------------------------------------------
_INPUTS = {
"int": ("Interests", "🎯", "Interested in {}", """
programming|Programming|program;coding;coder;software dev
ai|Artificial intelligence|artificial intelligence;ai;machine learning;deep learning;neural
data|Data and analytics|data;analytics;big data;visualiz
math|Mathematics|math;algebra;calculus
cybersecurity|Cybersecurity|cyber;security;hacking;ethical hack;pentest
hardware|Hardware and electronics|hardware;electronics;circuit;arduino;robot
web|Web development|web;website
mobile|Mobile apps|mobile app;android;ios;flutter
games|Game development|game;gaming
networking|Computer networks|network;router
biology|Biology|biolog;genetic;microbio
medicine|Medicine and health|medicine;medical;health;doctor
chemistry|Chemistry|chemi
physics|Physics|physic
environment|Environment|environment;climate;ecolog
teaching|Teaching|teach;tutor;educat
writing|Writing|writing;blog;storytelling;poetry;author
art|Art and drawing|art;draw;paint;sketch
music|Music|music;singing
video|Video and film|video;film;youtube;cinema
business|Business|business;management
finance|Finance|finance;bank;invest;stock
marketing|Marketing|marketing;advertis;brand
law|Law|law;legal;court
politics|Politics and governance|politic;governance;government
psychology|Psychology|psycholog;mental health;behavio
social_work|Social work|social work;ngo;charity;volunteer
sports|Sports and fitness|sport;fitness;gym;cricket;football
cooking|Cooking|cook;food;baking;chef
travel|Travel|travel;tour
agriculture|Agriculture|agricultur;farm;crop
architecture|Architecture|architect;building design
fashion|Fashion and textiles|fashion;textile;tailor
history|History|histor
languages|Languages|language;linguist
religion|Religion and Islamic studies|islam;religio;quran;theolog
aviation|Aviation|aviation;aircraft;airplane;flying
military|Military and defence|military;army;defen;armed forces
entrepreneurship|Entrepreneurship|entrepreneur;startup;own business
research|Research|research;experiment
"""),
"sk": ("Skills", "🛠️", "Skilled in {}", """
python|Python|python
cpp|C / C++|c++;c plus plus;c language
java|Java|java
javascript|JavaScript|javascript;js;nodejs;reactjs;react js
sql|SQL and databases|sql;database;mysql;postgres
html_css|HTML and CSS|html;css
algorithms|Algorithms and data structures|algorithm;data structure;leetcode;competitive programming
statistics|Statistics|statistic;probability
ml|Machine learning|machine learning;ml;scikit;tensorflow;pytorch
linux|Linux|linux;ubuntu;bash
excel|Excel and spreadsheets|excel;spreadsheet;google sheets
networking|Networking (CCNA, routers)|ccna;cisco;routing;tcp
electronics|Electronics and circuits|electronic;circuit;arduino;soldering
cad|CAD (AutoCAD, SolidWorks)|cad;autocad;solidworks;revit
drawing|Drawing and sketching|drawing;sketch
design_tools|Design tools (Figma, Photoshop)|figma;photoshop;illustrator;canva
video_editing|Video editing|video edit;premiere;capcut;davinci
photography|Photography|photograph;camera
writing|Writing skills|good at writing;writing skill;copywriting
public_speaking|Public speaking|public speaking;presentation;debate
teaching|Teaching others|tutoring;explain concepts;teaching experience
negotiation|Negotiation|negotiat
sales|Sales|sales;selling
accounting|Accounting|accounting;bookkeeping
budgeting|Budgeting|budget
project_mgmt|Project management|project management;scrum;agile
leadership|Leadership|leadership;led a team;team lead
teamwork|Teamwork|teamwork;team work;collaborat
problem_solving|Problem solving|problem solving;problem-solving;solve problems
critical_thinking|Critical thinking|critical thinking
research|Research skills|research skill;literature review
reading_data|Reading charts and data|charts;dashboard;power bi;tableau
attention_detail|Attention to detail|attention to detail;meticulous
time_mgmt|Time management|time management
empathy|Empathy and listening|empath;listening
counseling|Counseling|counsel
first_aid|First aid|first aid
lab_work|Laboratory work|lab work;laboratory work
math|Strong maths|good at math;strong in math
logic|Logical reasoning|logical reasoning;puzzle
english|English communication|english
urdu_writing|Urdu writing|urdu
arabic|Arabic|arabic
foreign_lang|Another foreign language|french;german;chinese;turkish;spanish
social_media|Social media|social media;instagram;tiktok;facebook
seo|SEO|seo;search engine
cooking|Cooking skills|good at cooking;can cook
driving|Driving|driving;driver
crafts|Handicrafts|craft;handmade
repair|Repairing things|repair;fix
fitness|Physical fitness|fitness;exercise;workout;physically fit
machinery|Machines and tools|machinery;workshop;mechanic;lathe
drone|Drones|drone
security_tools|Security tools (Kali, Wireshark)|kali;wireshark;nmap;burp;metasploit
cloud|Cloud (AWS, Azure)|cloud;aws;azure;gcp
devops|DevOps (Docker, CI/CD)|devops;docker;kubernetes;ci/cd
git|Git and GitHub|git;github
testing|Software testing|testing;qa;unit test
documentation|Documentation and reports|documentation;report writing
customer_service|Customer service|customer service;customer support
"""),
"pr": ("Personality", "🧩", "Is {}", """
curious|Curious|curious;love to learn
creative|Creative|creativ;original ideas
analytical|Analytical|analytic;analyz;analys
patient|Patient|patien
organized|Organized|organiz;organis
outgoing|Outgoing and sociable|outgoing;sociable;extrovert;talkative
introvert|Quiet and reserved|introvert;quiet;reserved;shy
calm|Calm under pressure|calm;composed
adventurous|Adventurous|adventur
risk_taker|Willing to take risks|risk
cautious|Cautious|cautious;careful
competitive|Competitive|competit
helpful|Helpful|helpful;helping
leader|Natural leader|leader;lead
independent|Independent|independen;self-driven
detail|Detail-oriented|detail
persistent|Persistent|persist;never give up;determined
adaptable|Adaptable|adaptab;flexib
honest|Honest|honest;integrity
empathetic|Empathetic|empathetic;caring;compassion
disciplined|Disciplined|disciplin
ambitious|Ambitious|ambiti
practical|Practical|practical;hands-on;hands on
imaginative|Imaginative|imaginat
logical|Logical|logical
confident|Confident|confiden
responsible|Responsible|responsib;reliable
energetic|Energetic|energetic;full of energy
reflective|Reflective|reflective;thoughtful
tech_savvy|Tech-savvy|tech-savvy;tech savvy;techie;good with computers
"""),
"wp": ("Work preferences", "🏢", "Prefers {}", """
remote|Working from home / remotely|remote;work from home;wfh
office|Working in an office|office
outdoor|Working outdoors|outdoor;field work
lab|Working in a laboratory|laboratory;lab
hospital|Working in a hospital or clinic|hospital;clinic
travel_often|Traveling for work|travel
stable_job|A stable, secure job|stable;secure job;job security
high_salary|A high salary|high salary;high pay;well paid;good salary
flexible_hours|Flexible working hours|flexible hours;flexible schedule
startup|Working in a startup|startup
govt_job|A government job|government job;govt;public sector
private_sector|Private sector|private sector;private company;multinational
freelance|Freelancing|freelanc
team|Working in a team|team
solo|Working alone|alone;solo
deadlines_ok|Handling deadlines|deadline
night_shift_ok|Night or shift work|night shift;shifts;night
creative_freedom|Creative freedom|creative freedom
helping_people|Helping people directly|help people;helping people
prestige|A respected, prestigious career|prestig;respected;status
fast_growth|Fast career growth|fast growth;quick promotion;growth
work_abroad|Working abroad|abroad;overseas;foreign country
low_stress|A low-stress job|low stress;low-stress;relaxed;stress-free
physical_work|Physically active work|physical work;on my feet
desk_work|Desk and computer work|desk;computer work;sitting
client_contact|Meeting clients|client;customer
leading_others|Leading and managing people|manage people;lead people;manager
continuous_learning|Continuous learning|keep learning;continuous learning
social_impact|Work with social impact|social impact;impact society
halal_income|Halal-compliant work only|halal;shariah;sharia;islamic
"""),
"ed": ("Education", "🎓", "Education: {}", """
matric_science|Matric (Science)|matric;science group
matric_arts|Matric (Arts)|arts group
fsc_premed|FSc Pre-Medical|pre-medical;premedical;pre medical
fsc_preeng|FSc Pre-Engineering|pre-engineering;pre engineering
ics|ICS (Computer Science)|ics
icom|I.Com (Commerce)|i.com;icom;commerce
fa|FA (Arts)|fa
a_levels|A-Levels|a-level;a level;o level
dae|DAE (Diploma)|dae;diploma
bs_cs|BS Computer Science|bscs;bs cs;computer science
bs_ai|BS Artificial Intelligence|bsai;bs ai;bs artificial intelligence
bs_se|BS Software Engineering|bsse;software engineering
bs_it|BS Information Technology|bsit;information technology
bs_ee|BS Electrical Engineering|electrical engineering
bs_me|BS Mechanical Engineering|mechanical engineering
bs_civil|BS Civil Engineering|civil engineering
bba|BBA / Business Administration|bba;business administration
bs_accounting|BS Accounting and Finance|accounting and finance;bs accounting
bs_psychology|BS Psychology|bs psychology
bs_english|BS English|bs english;english literature
bs_math|BS Mathematics|bs math;bs mathematics
bs_physics|BS Physics|bs physics
bs_chemistry|BS Chemistry|bs chemistry
bs_biology|BS Biology / Biotech|bs biology;biotechnology
bs_media|BS Mass Communication|mass communication;media studies
llb|LLB (Law)|llb
mbbs|MBBS / BDS|mbbs;bds
bs_education|BS / B.Ed Education|b.ed;bed;bs education
masters|Master's degree (or planning one)|masters;master's;master degree;mphil;m.phil
gpa_high|Strong grades (high GPA)|high gpa;good grades;top of class;3.5
"""),
"gl": ("Goals", "🏁", "Wants to {}", """
make_money|Earn a lot of money|earn;money;rich;wealth
help_society|Help society|help society;serve people;community
innovate|Innovate and invent|innovat;invent
be_boss|Be my own boss|own boss;be my own
job_security|Get a secure job|secure;job security
become_expert|Become an expert in my field|expert;master my field
work_life_balance|Keep a good work-life balance|work-life;work life;balance
fame|Become well known|famous;fame;well known
travel_world|Travel the world|travel the world;see the world
serve_country|Serve my country|serve my country;serve country;serve pakistan;nation
teach_others|Teach and mentor others|mentor;teach others
build_products|Build products|build product;build app;build things;create products
solve_hard_problems|Solve hard problems|hard problem;challenging problem;challeng
protect_people|Protect people|protect
create_art|Create art or content|create content;create art
lead_org|Lead an organization|lead an organi;run an organi;ceo
research_career|Build a research career|research career;researcher
quick_job|Get a job quickly|quick job;job quickly;job soon;immediately
phd|Do a PhD|phd;doctorate
family_time|Have time for family|family time;family
"""),
}

# ---------------------------------------------------------------------------
# 2. DERIVED PROFILE ASSERTIONS (40)   slug | statement
# ---------------------------------------------------------------------------
_DERIVED = """
tech_oriented|Technology-oriented profile
coder|Coder profile
data_minded|Data-minded profile
ai_minded|AI-minded profile
security_minded|Security-minded profile
hardware_minded|Hardware-minded profile
web_builder|Web-builder profile
mobile_builder|Mobile-app-builder profile
creative_type|Creative profile
designer|Designer profile
media_maker|Media-maker profile
writer_type|Writer profile
business_minded|Business-minded profile
finance_minded|Finance-minded profile
marketer|Marketer profile
legal_minded|Legal-minded profile
people_person|People-person profile
helper|Helper profile
teacher_type|Teacher profile
scientist_type|Scientist profile
lab_type|Laboratory profile
health_minded|Health-minded profile
engineer_type|Engineer profile
leader_type|Leader profile
entrepreneur_type|Entrepreneur profile
researcher_type|Researcher profile
analyst_type|Analyst profile
communicator|Communicator profile
organized_planner|Organized-planner profile
outdoor_type|Outdoor-worker profile
physical_type|Physically-active profile
stable_seeker|Stability-seeker profile
high_earner_goal|High-earning-goal profile
independent_worker|Independent-worker profile
team_player|Team-player profile
academic_path|Academic-path profile
service_oriented|Service-oriented profile
builder_type|Builder profile
languages_type|Language-lover profile
digital_nomad|Remote / digital-nomad profile
"""

# ---------------------------------------------------------------------------
# Build the assertion tables
# ---------------------------------------------------------------------------
CATEGORIES = {}          # prefix -> {title, emoji}
ASSERTIONS = {}          # id -> {text, label, type}
KEYWORDS = {}            # input id -> keywords for the NL parser
INPUT_IDS_BY_CAT = {}    # prefix -> [ids]

for _p, (_title, _emoji, _tpl, _block) in _INPUTS.items():
    CATEGORIES[_p] = {"title": _title, "emoji": _emoji}
    INPUT_IDS_BY_CAT[_p] = []
    for _line in _block.strip().splitlines():
        _slug, _label, _extra = [x.strip() for x in _line.split("|")]
        _id = f"{_p}_{_slug}"
        ASSERTIONS[_id] = {"text": _tpl.format(_label), "label": _label, "type": _title}
        KEYWORDS[_id] = [_label.lower()] + [k.strip() for k in _extra.split(";") if k.strip()]
        INPUT_IDS_BY_CAT[_p].append(_id)

INPUT_IDS = set(KEYWORDS)

for _line in _DERIVED.strip().splitlines():
    _slug, _text = _line.split("|")
    ASSERTIONS[f"d_{_slug}"] = {"text": _text, "label": _text, "type": "Derived profile"}

for _cid, (_t, _e, _s, _path) in CAREERS.items():
    ASSERTIONS[_cid] = {"text": f"Recommended career: {_t}", "label": _t, "type": "Career conclusion"}

# ---------------------------------------------------------------------------
# 3. RULES (100)
#    IF all of `needs` AND at least k of `any_of` THEN `then`  (certainty cf)
# ---------------------------------------------------------------------------
class Rule(NamedTuple):
    id: str
    then: str
    needs: tuple
    any_of: tuple
    k: int
    cf: float


_SPEC = [
# ---- Stage 1: build profile (R001-R040) -----------------------------------
("d_tech_oriented", "", "int_programming int_ai int_data int_cybersecurity int_hardware int_web int_mobile int_networking pr_tech_savvy ed_ics wp_desk_work", .80, 1),
("d_coder", "", "int_programming sk_python sk_cpp sk_java sk_javascript sk_algorithms", .90, 1),
("d_data_minded", "", "int_data sk_statistics sk_sql sk_reading_data int_math sk_excel", .85, 2),
("d_ai_minded", "int_ai", "sk_ml sk_python sk_statistics sk_math int_math ed_bs_ai", .90, 1),
("d_security_minded", "int_cybersecurity", "sk_security_tools sk_linux sk_networking pr_cautious int_networking", .85, 1),
("d_hardware_minded", "int_hardware", "sk_electronics sk_repair sk_machinery sk_cad ed_bs_ee ed_dae sk_drone", .85, 1),
("d_web_builder", "int_web", "sk_html_css sk_javascript sk_seo sk_design_tools", .85, 1),
("d_mobile_builder", "int_mobile", "sk_java sk_javascript sk_design_tools sk_testing", .80, 1),
("d_creative_type", "pr_creative", "int_art int_music int_video int_writing int_fashion wp_creative_freedom pr_imaginative gl_create_art ed_matric_arts", .85, 1),
("d_designer", "", "sk_drawing sk_design_tools sk_cad int_art int_architecture sk_crafts", .85, 2),
("d_media_maker", "", "sk_video_editing sk_photography int_video sk_social_media gl_create_art gl_fame ed_bs_media", .80, 1),
("d_writer_type", "int_writing", "sk_writing sk_english sk_urdu_writing int_history sk_documentation ed_bs_english ed_fa", .85, 1),
("d_business_minded", "int_business", "sk_negotiation sk_sales sk_project_mgmt pr_ambitious gl_make_money ed_bba wp_office", .85, 1),
("d_finance_minded", "int_finance", "sk_accounting sk_budgeting sk_excel sk_math ed_bs_accounting ed_icom", .85, 1),
("d_marketer", "int_marketing", "sk_social_media sk_seo sk_writing sk_design_tools pr_outgoing", .85, 1),
("d_legal_minded", "int_law", "sk_critical_thinking sk_public_speaking sk_negotiation int_politics pr_honest ed_llb wp_prestige", .85, 1),
("d_people_person", "", "pr_outgoing pr_helpful pr_empathetic sk_empathy sk_customer_service wp_team wp_client_contact", .75, 2),
("d_helper", "", "pr_helpful wp_helping_people gl_help_society int_social_work gl_protect_people pr_empathetic", .85, 2),
("d_teacher_type", "int_teaching", "sk_teaching sk_public_speaking pr_patient gl_teach_others ed_bs_education", .90, 1),
("d_scientist_type", "", "int_biology int_chemistry int_physics int_environment int_research sk_lab_work pr_curious ed_matric_science", .85, 2),
("d_lab_type", "", "sk_lab_work wp_lab pr_detail sk_attention_detail int_chemistry int_biology", .85, 2),
("d_health_minded", "int_medicine", "sk_first_aid wp_hospital pr_empathetic pr_calm ed_fsc_premed ed_mbbs", .90, 1),
("d_engineer_type", "", "sk_math int_physics sk_cad sk_electronics sk_machinery pr_practical sk_problem_solving ed_fsc_preeng ed_dae", .80, 3),
("d_leader_type", "", "pr_leader sk_leadership wp_leading_others gl_lead_org pr_confident", .85, 1),
("d_entrepreneur_type", "", "int_entrepreneurship pr_risk_taker gl_be_boss wp_startup pr_ambitious pr_competitive pr_persistent", .90, 2),
("d_researcher_type", "", "int_research sk_research gl_research_career gl_phd pr_reflective sk_critical_thinking gl_solve_hard_problems pr_introvert", .90, 2),
("d_analyst_type", "", "pr_analytical pr_logical sk_critical_thinking sk_logic sk_reading_data pr_detail wp_desk_work", .85, 2),
("d_communicator", "", "sk_public_speaking sk_negotiation sk_writing sk_english pr_confident pr_outgoing ed_bs_english", .75, 2),
("d_organized_planner", "", "pr_organized sk_time_mgmt sk_project_mgmt pr_disciplined pr_responsible wp_deadlines_ok", .80, 2),
("d_outdoor_type", "", "wp_outdoor pr_adventurous wp_travel_often int_environment int_agriculture int_sports int_travel sk_driving", .80, 2),
("d_physical_type", "", "sk_fitness wp_physical_work int_sports pr_energetic pr_competitive", .80, 2),
("d_stable_seeker", "", "wp_stable_job gl_job_security wp_govt_job pr_cautious gl_work_life_balance wp_low_stress gl_family_time gl_quick_job wp_office", .85, 2),
("d_high_earner_goal", "", "wp_high_salary gl_make_money pr_ambitious wp_fast_growth wp_private_sector wp_prestige", .85, 2),
("d_independent_worker", "", "pr_independent wp_solo wp_remote wp_freelance wp_flexible_hours pr_introvert", .85, 2),
("d_team_player", "", "wp_team sk_teamwork pr_helpful pr_adaptable pr_outgoing", .80, 2),
("d_academic_path", "", "gl_phd gl_research_career ed_masters ed_gpa_high gl_become_expert wp_continuous_learning ed_a_levels pr_persistent wp_prestige", .80, 1),
("d_service_oriented", "", "gl_serve_country gl_help_society wp_social_impact wp_govt_job gl_protect_people wp_helping_people", .80, 2),
("d_builder_type", "", "gl_build_products gl_innovate sk_problem_solving pr_practical int_hardware int_programming gl_solve_hard_problems", .85, 2),
("d_languages_type", "int_languages", "sk_english sk_urdu_writing sk_arabic sk_foreign_lang ed_bs_english", .85, 1),
("d_digital_nomad", "", "wp_remote wp_freelance wp_work_abroad wp_flexible_hours gl_travel_world wp_travel_often int_travel", .80, 2),
# ---- Stage 2: match careers (R041-R090) -----------------------------------
("c_ai_ml_engineer", "d_ai_minded d_coder", "sk_ml sk_python ed_bs_ai ed_bs_cs sk_math", .90, 1),
("c_data_scientist", "d_ai_minded", "d_data_minded sk_statistics sk_python sk_sql ed_bs_math", .88, 2),
("c_data_analyst", "d_data_minded", "d_analyst_type sk_excel sk_sql sk_reading_data", .85, 2),
("c_software_engineer", "d_coder", "sk_algorithms sk_git sk_testing sk_problem_solving d_team_player ed_bs_se ed_bs_cs ed_bs_it", .88, 2),
("c_web_developer", "d_web_builder d_coder", "sk_html_css sk_javascript sk_git", .85, 1),
("c_mobile_developer", "d_mobile_builder d_coder", "sk_java sk_javascript sk_testing sk_design_tools", .85, 1),
("c_game_developer", "int_games d_coder", "sk_cpp sk_algorithms pr_creative sk_math", .85, 1),
("c_cybersecurity_analyst", "d_security_minded", "sk_security_tools sk_linux sk_networking pr_detail d_coder", .90, 1),
("c_network_engineer", "int_networking", "sk_networking sk_linux sk_security_tools ed_bs_it", .85, 1),
("c_cloud_engineer", "sk_cloud", "sk_linux sk_devops sk_networking d_tech_oriented", .85, 2),
("c_devops_engineer", "sk_devops", "sk_linux sk_cloud sk_git sk_testing", .85, 1),
("c_embedded_engineer", "d_hardware_minded d_coder", "sk_electronics sk_cpp ed_bs_ee", .85, 1),
("c_electrical_engineer", "d_engineer_type d_hardware_minded", "sk_electronics int_physics ed_bs_ee ed_fsc_preeng", .85, 1),
("c_mechanical_engineer", "d_engineer_type", "sk_cad sk_machinery int_physics ed_bs_me ed_fsc_preeng", .85, 2),
("c_civil_engineer", "d_engineer_type wp_outdoor", "sk_cad sk_project_mgmt ed_bs_civil int_architecture", .85, 1),
("c_architect", "int_architecture d_designer", "sk_cad sk_drawing pr_imaginative", .88, 1),
("c_ui_ux_designer", "d_designer", "sk_design_tools int_web int_mobile sk_research pr_empathetic", .85, 1),
("c_graphic_designer", "d_designer d_creative_type", "sk_design_tools sk_drawing int_art sk_social_media", .85, 1),
("c_video_editor", "d_media_maker", "sk_video_editing int_video sk_photography", .85, 1),
("c_content_writer", "d_writer_type", "sk_seo sk_social_media sk_english d_digital_nomad d_independent_worker", .85, 2),
("c_journalist", "d_writer_type d_communicator", "int_politics int_history pr_curious pr_honest ed_bs_media", .85, 1),
("c_digital_marketer", "d_marketer", "sk_seo sk_social_media sk_design_tools sk_writing", .88, 2),
("c_business_analyst", "d_business_minded d_analyst_type", "sk_excel sk_sql sk_documentation", .85, 1),
("c_project_manager", "d_organized_planner d_leader_type", "sk_project_mgmt sk_time_mgmt sk_teamwork d_team_player", .88, 1),
("c_entrepreneur", "d_entrepreneur_type", "wp_startup gl_be_boss pr_risk_taker d_leader_type d_high_earner_goal", .90, 2),
("c_accountant", "d_finance_minded", "pr_detail sk_accounting sk_budgeting ed_bs_accounting ed_icom sk_attention_detail", .88, 2),
("c_financial_analyst", "d_finance_minded", "d_analyst_type sk_excel sk_statistics sk_budgeting d_high_earner_goal", .85, 2),
("c_islamic_banker", "d_finance_minded wp_halal_income", "int_religion sk_accounting sk_arabic ed_bs_accounting sk_excel", .88, 1),
("c_lawyer", "d_legal_minded", "sk_public_speaking sk_critical_thinking ed_llb int_politics", .90, 2),
("c_civil_servant", "d_service_oriented d_stable_seeker", "wp_govt_job gl_serve_country int_politics sk_english", .88, 2),
("c_teacher", "d_teacher_type", "pr_patient sk_public_speaking ed_bs_education wp_helping_people d_helper", .90, 1),
("c_professor", "d_teacher_type d_academic_path", "gl_phd ed_masters gl_research_career", .88, 1),
("c_researcher", "d_researcher_type", "d_scientist_type d_ai_minded d_academic_path", .85, 1),
("c_psychologist", "int_psychology d_helper", "pr_empathetic sk_counseling ed_bs_psychology pr_reflective", .88, 1),
("c_counselor", "d_helper", "sk_counseling sk_empathy pr_patient pr_calm int_psychology d_people_person", .85, 2),
("c_social_worker", "int_social_work d_service_oriented", "pr_empathetic gl_help_society wp_social_impact", .85, 1),
("c_doctor", "d_health_minded", "d_scientist_type int_biology ed_fsc_premed ed_mbbs pr_calm pr_responsible sk_first_aid", .90, 2),
("c_pharmacist", "d_health_minded", "d_lab_type int_chemistry pr_detail sk_attention_detail ed_fsc_premed", .85, 2),
("c_nurse", "d_health_minded d_helper", "wp_hospital sk_first_aid pr_empathetic wp_night_shift_ok d_people_person", .85, 2),
("c_lab_technician", "d_lab_type", "wp_lab sk_attention_detail pr_patient int_biology", .85, 1),
("c_biotechnologist", "int_biology", "d_scientist_type sk_lab_work ed_bs_biology gl_research_career int_medicine", .88, 2),
("c_env_scientist", "int_environment", "d_scientist_type wp_outdoor sk_research gl_help_society", .85, 2),
("c_agri_expert", "int_agriculture", "d_outdoor_type int_environment sk_machinery int_biology", .85, 1),
("c_chemist", "int_chemistry", "d_lab_type ed_bs_chemistry pr_detail sk_math", .85, 1),
("c_physicist", "int_physics", "sk_math ed_bs_physics d_researcher_type pr_analytical d_academic_path", .85, 2),
("c_pilot", "int_aviation", "pr_calm pr_responsible sk_attention_detail wp_travel_often pr_confident", .88, 2),
("c_army_officer", "int_military", "d_leader_type d_physical_type gl_serve_country pr_disciplined pr_responsible", .88, 2),
("c_sports_coach", "int_sports", "d_physical_type sk_teaching pr_leader pr_energetic d_leader_type", .85, 2),
("c_chef", "int_cooking", "sk_cooking pr_creative pr_energetic wp_halal_income wp_night_shift_ok", .85, 2),
("c_translator", "d_languages_type", "sk_english sk_arabic sk_foreign_lang sk_urdu_writing wp_remote", .85, 2),
# ---- Stage 3: boost evidence with education / extra profiles (R091-R100) --
("c_ai_ml_engineer", "ed_bs_ai d_ai_minded", "", .80, 0),
("c_software_engineer", "d_coder", "ed_bs_cs ed_bs_se ed_bs_it", .75, 1),
("c_data_scientist", "d_data_minded", "ed_bs_math ed_bs_ai ed_masters", .70, 1),
("c_cybersecurity_analyst", "d_security_minded d_coder", "", .75, 0),
("c_entrepreneur", "d_entrepreneur_type d_builder_type", "", .80, 0),
("c_web_developer", "d_digital_nomad d_web_builder", "", .70, 0),
("c_content_writer", "d_digital_nomad d_writer_type", "", .70, 0),
("c_researcher", "d_ai_minded d_academic_path", "", .80, 0),
("c_professor", "d_academic_path d_teacher_type ed_masters", "", .80, 0),
("c_project_manager", "d_organized_planner d_business_minded", "", .75, 0),
]

RULES = [
    Rule(f"R{i:03d}", then, tuple(needs.split()), tuple(anyof.split()), k, cf)
    for i, (then, needs, anyof, cf, k) in enumerate(_SPEC, start=1)
]

STAGE_NAMES = {1: "1 · Build profile", 2: "2 · Match career", 3: "3 · Boost evidence"}


def rule_stage(rule):
    n = int(rule.id[1:])
    return 1 if n <= 40 else 2 if n <= 90 else 3


def rule_text(rule):
    parts = [ASSERTIONS[a]["text"] for a in rule.needs]
    if rule.any_of:
        names = "; ".join(ASSERTIONS[a]["label"] for a in rule.any_of)
        parts.append(f"at least {rule.k} of ({names})")
    return "IF " + " AND ".join(parts) + " THEN " + ASSERTIONS[rule.then]["text"]


def validate():
    """Sanity checks used by check_kb.py."""
    problems = []
    for r in RULES:
        for a in r.needs + r.any_of + (r.then,):
            if a not in ASSERTIONS:
                problems.append(f"{r.id}: unknown assertion {a}")
        if r.k > len(r.any_of):
            problems.append(f"{r.id}: k larger than list")
    derived = {a for a in ASSERTIONS if a.startswith("d_")}
    concluded = {r.then for r in RULES}
    for a in derived | set(CAREERS):
        if a not in concluded:
            problems.append(f"no rule concludes {a}")
    return problems
