import json
import time
import random
import os
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RESUME_FILE = os.path.join(BASE_DIR, "student_profile.json")
OUTPUT_FILE = os.path.join(BASE_DIR, "scraped_jobs.json")
TARGET_JOB_COUNT = 300  

SEARCH_KEYWORDS = [
    "Machine Learning Engineer",
    "Data Scientist",
    "Python Developer",
    "AI Engineer"
]

def load_resume_config(filepath):
    """
    Parses the complex nested JSON structure to extract a flat list of skills.
    """
    if not os.path.exists(filepath):
        print(f"❌ Error: '{filepath}' not found.")
        exit()
    
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 1. Navigate to the skills dictionary
    # structure: student_profile -> skills -> {languages: [], frameworks: [], tools: []}
    try:
        profile = data.get("student_profile", {})
        skills_dict = profile.get("skills", {})
        
        # 2. Flatten all categories into one list
        all_skills = []
        for category, skill_list in skills_dict.items():
            if isinstance(skill_list, list):
                all_skills.extend(skill_list)
        
        # 3. Normalize to lowercase for matching
        data['skills'] = [s.lower() for s in all_skills]
        
        # Print to confirm it worked
        print(f"✅ Loaded {len(data['skills'])} skills from resume: {data['skills']}")
        
    except Exception as e:
        print(f"⚠️ Error parsing resume JSON: {e}")
        data['skills'] = [] # Fallback to empty if structure is wrong

    return data

def init_driver():
    """
    Starts Chrome on Mac.
    REMOVED 'version_main' to let the library auto-detect your Mac's Chrome version.
    """
    options = uc.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-popup-blocking")
    
    # These flags are often required for stability on Mac/Linux
    options.add_argument("--no-sandbox") 
    options.add_argument("--disable-dev-shm-usage")

    # Session Persistence
    base_path = os.path.dirname(os.path.abspath(__file__))
    profile_path = os.path.join(base_path, "chrome_profile")
    options.add_argument(f"--user-data-dir={profile_path}") 

    # 🛑 CHANGE: Removed 'version_main=144'. 
    # Let the script find the version automatically.
    driver = uc.Chrome(options=options, version_main=144)
    return driver

def human_sleep(min_s=2, max_s=4):
    time.sleep(random.uniform(min_s, max_s))

def append_to_json(job_entry):
    data = []
    if os.path.exists(OUTPUT_FILE):
        try:
            with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    data.append(job_entry)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def get_current_count():
    if not os.path.exists(OUTPUT_FILE): return 0
    try:
        with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
            return len(json.load(f))
    except: return 0

def scrape_linkedin(driver, resume_data):
    total_scraped = get_current_count()
    
    for role in SEARCH_KEYWORDS:
        if total_scraped >= TARGET_JOB_COUNT: break
        print(f"\n🚀 STARTING SEARCH: {role}")
        
        for page_num in range(15):
            if total_scraped >= TARGET_JOB_COUNT: break
            
            offset = page_num * 25
            url = f"https://www.linkedin.com/jobs/search/?keywords={role}&start={offset}"
            
            print(f"   📄 Page {page_num + 1}...")
            driver.get(url)
            human_sleep(5, 7)

            try:
                job_cards = driver.find_elements(By.CLASS_NAME, "job-card-container")
            except:
                continue

            if not job_cards:
                print("   ⚠️ No more jobs found.")
                break

            for card in job_cards:
                if total_scraped >= TARGET_JOB_COUNT: break
                
                try:
                    # Scroll to card
                    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", card)
                    human_sleep(1, 2)
                    
                    # --- 1. EXTRACT TITLE & COMPANY ---
                    card_html = card.get_attribute('outerHTML')
                    soup = BeautifulSoup(card_html, "html.parser")
                    
                    # FIND TITLE
                    title_tag = soup.find("div", class_="artdeco-entity-lockup__title") or \
                                soup.find("strong") or \
                                soup.find("h3", class_="job-card-list__title")
                    job_title = title_tag.get_text(strip=True) if title_tag else "Unknown Title"

                    # FIND COMPANY
                    company_tag = soup.find("div", class_="artdeco-entity-lockup__subtitle")
                    if not company_tag:
                        company_tag = soup.find("div", class_="job-card-container__primary-description")
                    if not company_tag:
                         company_tag = soup.find("span", class_="job-card-container__primary-description")
                    
                    company_name = company_tag.get_text(strip=True) if company_tag else "Unknown Company"

                    if '\n' in company_name:
                        company_name = company_name.split('\n')[0]
                    
                    # Fallback text check
                    if company_name == job_title or company_name == "Unknown Company":
                        text_lines = [line.strip() for line in card.text.split('\n') if line.strip()]
                        if len(text_lines) >= 2 and text_lines[0] != text_lines[1]:
                             if text_lines[0] == "Promoted":
                                 company_name = text_lines[2] if len(text_lines) > 2 else "Unknown"
                             else:
                                 company_name = text_lines[1]

                    # --- 2. CLICK & GET SKILLS ---
                    try:
                        card.click()
                    except:
                        driver.execute_script("arguments[0].click();", card)

                    human_sleep(2, 3) 
                    
                    page_soup = BeautifulSoup(driver.page_source, "html.parser")
                    desc_box = page_soup.find("div", {"id": "job-details"}) or \
                               page_soup.find("div", class_="jobs-description__content") or \
                               page_soup.find("div", class_="jobs-box__html-content")
                    
                    full_desc_text = desc_box.get_text(strip=True).lower() if desc_box else ""
                    if not full_desc_text: continue 

                    matched_skills = [s for s in resume_data['skills'] if s in full_desc_text]

                    # --- 3. SAVE ---
                    job_entry = {
                        "search_query": role,
                        "title": job_title,
                        "company": company_name,
                        "matched_skills": matched_skills,
                        "apply_link": driver.current_url
                    }
                    
                    append_to_json(job_entry)
                    total_scraped += 1
                    print(f"      + Saved #{total_scraped}: {job_title} at {company_name}")

                except Exception as e:
                    continue
            
            print("   ☕ Page done. Resting...")
            human_sleep(6, 10)

if __name__ == "__main__":
    resume_config = load_resume_config(RESUME_FILE)
    driver = init_driver()

    try:
        driver.get("https://www.linkedin.com/login")
        print("\n LOG IN MANUALLY NOW.")
        input("Press ENTER here after you are logged in...")
        
        scrape_linkedin(driver, resume_config)
        print(f"\n DONE! Saved {get_current_count()} jobs.")
        
    finally:
        driver.quit()