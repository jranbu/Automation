from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import time
import traceback
import config

def _screenshot_first_n_columns(driver, root_element, screenshot_path, visible_columns=3):
    root_element.screenshot(screenshot_path)

def run_report_process(config_class):
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)
    try:
        # ---------------- LOGIN ----------------
        print("Opening login page...")
        driver.get(config_class.BASE_URL)
        email_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))
        )
        email_input.clear()
        email_input.send_keys(config_class.USER)
        password_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='password']"))
        )
        password_input.clear()
        password_input.send_keys(config_class.PASS)
        login_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]"))
        )
        login_btn.click()
        print("Login successful")
        time.sleep(5)
        # ---------------- NAVIGATE ----------------
        driver.get(config_class.REPORTS_URL)
        print("Reports page loaded")
        # ---------------- SEARCH ----------------
        search_box = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@placeholder='Search for a report']")
            )
        )
        search_box.clear()
        search_box.send_keys("LP SLA Report")
        print("Report searched")
        time.sleep(3)
        # ?? Click report (IMPORTANT STEP)
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[normalize-space(text())='LP SLA Report']")
            )
        ).click()
        print("LP SLA Report opened successfully")
        # ---------------- REFRESH FIX ----------------
        wait.until(
            EC.element_to_be_clickable((By.ID, "refresh-report-V3y1MeXr2J"))
        ).click()
        print("Refresh clicked")
        today = datetime.today().strftime("%Y-%m-%d")
        start_input = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Start Date']"))
        )
        driver.execute_script("arguments[0].click();", start_input)
        start_day = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//td[@title='{today}']"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", start_day
        )
        driver.execute_script("arguments[0].click();", start_day)
        print("Start Date ? Today")
        end_input = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='End Date']"))
        )
        driver.execute_script("arguments[0].click();", end_input)
        end_day = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//td[@title='{today}']"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", end_day
        )
        driver.execute_script("arguments[0].click();", end_day)
        print("End Date ? Today")
        save_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'SAVE')]"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", save_btn
        )
        driver.execute_script("arguments[0].click();", save_btn)
        print("Saved Successfully")
        time.sleep(3)
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/dashboards')]"))
        ).click()
        print("Dashboard icon clicked")
        time.sleep(3)
        driver.get("https://reportplus.mizopower.com/dashboards/50")
        print("Dashboard Opened")
        time.sleep(3)
        print("Trying to click refresh icon...")
        icons = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'header-icons')]")
            )
        )
        print(f"Found {len(icons)} header icons")
        refresh_icon = icons[2]
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", refresh_icon
        )
        time.sleep(1)
        driver.execute_script("arguments[0].click();", refresh_icon)
        print("Refresh icon clicked successfully")
        wait.until(
            EC.visibility_of_element_located((By.XPATH, "//div[text()='Refresh Reports']"))
        )
        time.sleep(2)
        daily_refresh = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//div[@class='report-refresh-card']"
                "[.//div[contains(normalize-space(),'Daily SLA SAT Meters')]]"
                "//div[contains(@class,'report-actions')]"
            ))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", daily_refresh
        )
        time.sleep(1)
        driver.execute_script("arguments[0].click();", daily_refresh)
        print("Daily SLA SAT Meters refreshed")
        today = datetime.today().strftime("%Y-%m-%d")
        start_input = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Start Date']"))
        )
        driver.execute_script("arguments[0].click();", start_input)
        start_day = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//td[@title='{today}']"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", start_day
        )
        driver.execute_script("arguments[0].click();", start_day)
        print("Start Date ? Today")
        end_input = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='End Date']"))
        )
        driver.execute_script("arguments[0].click();", end_input)
        end_day = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//td[@title='{today}']"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", end_day
        )
        driver.execute_script("arguments[0].click();", end_day)
        print("End Date ? Today")
        save_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'SAVE')]"))
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", save_btn
        )
        driver.execute_script("arguments[0].click();", save_btn)
        print("Saved Successfully")
        close_btn = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[name()='svg' and @data-icon='close']")
            )
        )
        time.sleep(1)
        close_btn.click()
        print("Popup closed")
        icons = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'header-icons')]")
            )
        )
        print(f"Found {len(icons)} header icons")
        dashboard_icon = icons[3]
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", dashboard_icon
        )
        time.sleep(1)
        driver.execute_script("arguments[0].click();", dashboard_icon)
        print("Dashboard refreshed")
        refresh_now = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[text()='Refresh Now']"))
        )
        time.sleep(1)
        refresh_now.click()
        print("Refresh Now clicked")
        icons = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'header-icons')]")
            )
        )
        print(f"Found {len(icons)} header icons")
        dashboard_icon = icons[1]
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", dashboard_icon
        )
        time.sleep(1)
        driver.execute_script("arguments[0].click();", dashboard_icon)
        print("Filter option opened")
        date_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'Date')]"))
        )
        time.sleep(1)
        date_btn.click()
        print("Date clicked")
        date_panel = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[contains(@class,'date-filter-panel-button')]")
            )
        )
        time.sleep(1)
        date_panel.click()
        print("Date panel opened")
        yesterday_btn = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//span[contains(text(),'Yesterday')]")
            )
        )
        time.sleep(1)
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", yesterday_btn
        )
        time.sleep(1)
        driver.execute_script("arguments[0].click();", yesterday_btn)
        print("Yesterday clicked")
        apply_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[text()='Apply Filter']"))
        )
        time.sleep(1)
        apply_btn.click()
        print("Filter applied")
        time.sleep(2)
        close_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(@class,'ant-drawer-close')]"))
        )
        time.sleep(1)
        close_btn.click()
        print("Drawer closed")
        table_title = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[contains(text(),'Day wise Block Load SLA')]")
            )
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", table_title
        )
        print("Scrolled to Day wise Block Load SLA table")
        time.sleep(2)
        title = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[contains(text(),'Day wise Block Load SLA')]")
            )
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", title
        )
        time.sleep(2)
        print("Title found")

        # Locate the Day wise Block Load SLA section and read the SLA value
        print("Looking for Day wise Block Load SLA section...")
        section = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//*[contains(text(),'Day wise Block Load SLA')]/ancestor::div[8]"
            ))
        )
        screenshot_root = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//*[contains(text(),'Day wise Block Load SLA')]/ancestor::div[8]"
            ))
        )
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", screenshot_root)
        time.sleep(2)
        print("SLA section found")

        table_elements = section.find_elements(By.XPATH, ".//table")
        sla_value = None
        screenshot_name = f"daywise_block_load_sla_{today}.png"

        if table_elements:
            table = None
            for candidate in table_elements:
                header_cells = candidate.find_elements(By.XPATH, ".//tr[1]/*[self::th or self::td]")
                if len(header_cells) >= 3:
                    table = candidate
                    break
            if table is None:
                table = table_elements[0]

            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", table)
            time.sleep(2)
            print("HTML table found in SLA section")

            rows = table.find_elements(By.XPATH, ".//tbody/tr")
            print(f"Day wise Block Load SLA table row count: {len(rows)}")
            if len(rows) < 3:
                debug_name = f"debug_daywise_block_load_sla_rows_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                driver.save_screenshot(debug_name)
                raise Exception(
                    f"Expected at least 3 rows in the Day wise Block Load SLA table, found {len(rows)}. Saved debug screenshot: {debug_name}"
                )

            row_cell = rows[2].find_element(By.XPATH, ".//td[1]")
            sla_text = (row_cell.text or row_cell.get_attribute('textContent') or '').strip()
            print(f"Third row first column value: {sla_text}")
            if not sla_text:
                debug_name = f"debug_daywise_block_load_sla_empty_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                driver.save_screenshot(debug_name)
                raise Exception(
                    f"Found the third row but could not read text. Saved debug screenshot: {debug_name}"
                )

            sla_value = float(sla_text.replace('%', '').strip())
            _screenshot_first_n_columns(driver, screenshot_root, screenshot_name, visible_columns=3)
        else:
            print("No HTML table found; trying dashboard-style SLA widget...")
            percent_elements = section.find_elements(By.XPATH, ".//*[contains(text(), '%')]")
            print(f"Found {len(percent_elements)} percent text elements in SLA section")
            
            if len(percent_elements) == 0:
                print("No percent text found; dumping section structure...")
                section_html = section.get_attribute('outerHTML')
                print(f"Section HTML (first 1000 chars): {section_html[:1000]}")
                
                all_text_elements = section.find_elements(By.XPATH, ".//*")
                print(f"Total child elements in section: {len(all_text_elements)}")
                for idx, elem in enumerate(all_text_elements[:20]):
                    try:
                        text = elem.text.strip()
                        if text:
                            print(f"  Element {idx}: {text[:100]}")
                    except:
                        pass
                
                debug_name = f"debug_daywise_block_load_sla_widget_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                section.screenshot(debug_name)
                raise Exception(
                    f"Expected to find SLA percentage values in the widget, but found 0 percent text elements. Saved debug screenshot: {debug_name}"
                )
            
            if len(percent_elements) < 3:
                debug_name = f"debug_daywise_block_load_sla_widget_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                section.screenshot(debug_name)
                raise Exception(
                    f"Expected at least 3 percent values in the SLA widget, found {len(percent_elements)}. Saved debug screenshot: {debug_name}"
                )

            print("Looking for LS 8 Hrs value specifically...")
            sla_text = None
            import re

            ls_8hrs_labels = section.find_elements(By.XPATH, ".//*[contains(normalize-space(.), 'LS 8 Hrs') or contains(normalize-space(.), 'LS 8 Hrs [%]')]")
            print(f"Found {len(ls_8hrs_labels)} LS 8 Hrs label candidates")

            for idx, label_elem in enumerate(ls_8hrs_labels):
                label_text = label_elem.text.strip()
                print(f"  Label {idx}: {label_text}")
                if not label_text:
                    continue

                # Try the dashboard widget row-final-value directly after the LS 8 Hrs label
                try:
                    value_elem = label_elem.find_element(By.XPATH, "following::div[contains(@class, 'row-final-value')][1]")
                    value_text = (value_elem.text or value_elem.get_attribute('textContent') or '').strip()
                    print(f"    Found row-final-value sibling: {value_text}")
                    if value_text and re.search(r"(\d+(?:\.\d+)?)\s*%", value_text):
                        sla_text = value_text
                        break
                except Exception as exc:
                    print(f"    row-final-value sibling not found: {exc}")

                # Try row-final-value values inside the label's parent block
                try:
                    parent = label_elem.find_element(By.XPATH, "ancestor::div[1]")
                    nearby_values = parent.find_elements(By.XPATH, ".//div[contains(@class, 'row-final-value')]")
                    print(f"    Found {len(nearby_values)} nearby row-final-value candidates")
                    for nidx, near in enumerate(nearby_values):
                        near_text = (near.text or near.get_attribute('textContent') or '').strip()
                        print(f"      Nearby {nidx}: {near_text}")
                        if near_text and re.search(r"(\d+(?:\.\d+)?)\s*%", near_text):
                            sla_text = near_text
                            break
                    if sla_text:
                        break
                except Exception as exc:
                    print(f"    no nearby row-final-value elements: {exc}")

            if not sla_text:
                print("LS 8 Hrs label search did not find a percent value; checking full section for related label/value patterns...")
                candidate_elements = section.find_elements(By.XPATH, ".//*[contains(normalize-space(.), 'LS 8 Hrs') or contains(normalize-space(.), '%')]")
                for idx, elem in enumerate(candidate_elements):
                    elem_text = elem.text.strip()
                    print(f"  Element {idx}: {elem_text}")
                    if 'LS 8 Hrs' in elem_text and '%' in elem_text:
                        sla_text = elem_text
                        break
                    if 'LS 8 Hrs' in elem_text:
                        try:
                            relative = elem.find_element(By.XPATH, "following::div[contains(@class, 'row-final-value')][1]")
                            rel_text = (relative.text or relative.get_attribute('textContent') or '').strip()
                            print(f"    Found relative row-final-value: {rel_text}")
                            if re.search(r"(\d+(?:\.\d+)?)\s*%", rel_text):
                                sla_text = rel_text
                                break
                        except Exception:
                            pass

            if not sla_text:
                print("Falling back to any numeric percent value in section...")
                for idx, elem in enumerate(percent_elements):
                    elem_text = elem.text.strip()
                    print(f"  Candidate {idx}: {elem_text}")
                    if re.search(r"(\d+(?:\.\d+)?)\s*%", elem_text):
                        sla_text = elem_text
                        print(f"  -> Using numeric percent candidate: {sla_text}")
                        break

            if not sla_text:
                debug_name = f"debug_daywise_block_load_sla_widget_text_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                section.screenshot(debug_name)
                raise Exception(
                    f"Unable to locate an SLA percentage for LS 8 Hrs. Saved debug screenshot: {debug_name}"
                )

            print(f"SLA text to parse: {sla_text}")
            match = re.search(r"(\d+(?:\.\d+)?)\s*%", sla_text)
            if not match:
                debug_name = f"debug_daywise_block_load_sla_widget_text_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                section.screenshot(debug_name)
                raise Exception(
                    f"Unable to parse SLA percentage from text '{sla_text}'. Saved debug screenshot: {debug_name}"
                )

            sla_value = float(match.group(1))
            _screenshot_first_n_columns(driver, screenshot_root, screenshot_name, visible_columns=3)

        print(f"Screenshot captured: {screenshot_name}")

        if sla_value >= config_class.SLA_THRESHOLD:
            print(f"SLA at or above threshold ({sla_value}%), normal report will be sent.")
        else:
            print(f"SLA below threshold ({sla_value}%), escalation email will be sent at {config_class.ESCALATION_HOUR}:00.")

        return screenshot_name, sla_value
    except Exception as e:
        print("Error inside scrapper:", e)
        print(traceback.format_exc())
        raise
    finally:
        driver.quit()
