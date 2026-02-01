import json
import time
import random
import os
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup

# --- CONFIGURATION ---
RESUME_FILE = "resume.json"
OUTPUT_FILE = "final_jobs_data.json"
TARGET_JOB_COUNT = 300  

SEARCH_KEYWORDS = [
    "Machine Learning Engineer",
    "Data Scientist",
    "Python Developer",
    "AI Engineer"
]

def load_resume_config(filepath):
    if not os.path.exists(filepath):
        print(f"Error: '{filepath}' not found.")
        exit()
    with open(filepath, 'r') as f:
        data = json.load(f)
    data['skills'] = [s.lower() for s in data.get('skills', [])]
    return data

def init_driver():
    options = uc.ChromeOptions()
    options.add_argument("--start-maximized")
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
        print(f"\n STARTING SEARCH: {role}")
        
        for page_num in range(15):
            if total_scraped >= TARGET_JOB_COUNT: break
            
            offset = page_num * 25
            url = f"https://www.linkedin.com/jobs/search/?keywords={role}&start={offset}"
            
            print(f"  Page {page_num + 1}...")
            driver.get(url)
            human_sleep(5, 7)

            try:
                job_cards = driver.find_elements(By.CLASS_NAME, "job-card-container")
            except:
                continue

            if not job_cards:
                print("    No more jobs found.")
                break

            for card in job_cards:
                if total_scraped >= TARGET_JOB_COUNT: break
                
                try:
                    # Scroll to card
                    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", card)
                    human_sleep(1, 2)
                    
                    # --- 1. EXTRACT TITLE & COMPANY (Selector Strategy) ---
                    # We grab the HTML of the card and parse it with BeautifulSoup
                    # This is more precise than guessing line numbers.
                    
                    card_html = card.get_attribute('outerHTML')
                    soup = BeautifulSoup(card_html, "html.parser")
                    
                    # FIND TITLE
                    # We try the most common class names for Title
                    title_tag = soup.find("div", class_="artdeco-entity-lockup__title") or \
                                soup.find("strong") or \
                                soup.find("h3", class_="job-card-list__title")
                    
                    job_title = title_tag.get_text(strip=True) if title_tag else "Unknown Title"

                    # FIND COMPANY
                    # We try the most common class names for Company
                    # Strategy 1: The subtitle class (most common)
                    company_tag = soup.find("div", class_="artdeco-entity-lockup__subtitle")
                    
                    # Strategy 2: If that fails, look for the 'primary-description' class
                    if not company_tag:
                        company_tag = soup.find("div", class_="job-card-container__primary-description")
                    
                    # Strategy 3: Look for any specific span that is NOT the title
                    if not company_tag:
                         company_tag = soup.find("span", class_="job-card-container__primary-description")
                    
                    company_name = company_tag.get_text(strip=True) if company_tag else "Unknown Company"

                    # CLEANUP: Sometimes company text includes "3 days ago" or "Promoted".
                    # Usually company name is the FIRST part if there are dots/newlines.
                    if '\n' in company_name:
                        company_name = company_name.split('\n')[0]
                    
                    # Extra Check: If Company == Title, it failed. Try getting raw text lines as fallback.
                    if company_name == job_title or company_name == "Unknown Company":
                        text_lines = [line.strip() for line in card.text.split('\n') if line.strip()]
                        # If we have at least 2 distinct lines, assume line 2 is company
                        if len(text_lines) >= 2 and text_lines[0] != text_lines[1]:
                             # Skip "Promoted" if it's the first line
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
            
            print("    Page done. Resting...")
            human_sleep(6, 10)

if __name__ == "__main__":
    resume_config = load_resume_config(RESUME_FILE)
    driver = init_driver()

    try:
        driver.get("https://www.linkedin.com/login")
        print("\n LOG IN MANUALLY NOW.")
        input(" Press ENTER here after you are logged in...")
        
        scrape_linkedin(driver, resume_config)
        print(f"\n DONE! Saved {get_current_count()} jobs.")
        
    finally:
        driver.quit()