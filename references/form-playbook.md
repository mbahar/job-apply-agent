# Form playbook

Mechanics that proved reliable across many real submissions. These assume the Claude in Chrome browser tools (`find`, `computer`, `javascript_tool`, `file_upload`, `browser_batch`); adapt the names to whichever browser tools are available.

## General rules

- **Get the question list before opening the form** whenever the system exposes it (Greenhouse does), so you know every required field and the exact option labels.
- **Upload the CV first** on systems that parse it (Ashby, Workable, Kula), and wait about three seconds; the parse re-renders the form and wipes earlier entries.
- `file_upload` needs the actual file input's ref from `find`, and the file must be in the session's outputs or uploads folder.
- Ref-based clicks sometimes stop registering after a file upload. After each batch, read the form back with JavaScript; redo anything that did not stick, by screenshot coordinates if necessary.
- **Plain text inputs** in React forms: set them with the native value setter and dispatch events.

  ```js
  const set=(el,v)=>{const p=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(p,'value').set.call(el,v);
    ['input','change','blur'].forEach(t=>el.dispatchEvent(new Event(t,{bubbles:true})));};
  ```

- **Dropdown comboboxes (react-select)** cannot be set from JavaScript. Click the field by its ref, type the option text (or a unique fragment such as "wish" for "I don't wish to answer"), and press Enter. To see the options, click the field and read `.select__menu [role=option]`.
- When the first click on a Submit button does nothing, scroll it into view, take its bounding-box centre from JavaScript, and click those coordinates.
- **Verify every submission** by reading the confirmation page or success message. If the page instead scrolls to the top, read the error messages and fix them.
- **No cover-letter field?** Note it in the tracker. If the form only accepts a cover-letter file, generate a PDF with `scripts/cover_letter_pdf.py` and upload it.
- Close each tab when the application is done.

## Greenhouse

- Use the embed URL: `https://job-boards.greenhouse.io/embed/job_app?for={org}&token={job_id}`.
- Fetch questions and option labels first: `scripts/gh_questions.py {org} {job_id}`.
- Required even when not listed by the API: **Country** (phone; type "United States", Enter) and **Location (City)** (type the city, wait two seconds, Enter).
- Cover letter: click "Enter manually" (clicking it with `element.click()` in JavaScript is the most reliable), then set `#cover_letter_text`.
- Required checkboxes (privacy acknowledgment, demographic-data consent): `element.click()` and confirm `checked`. A demographic-data consent box can block submission with "Please accept the terms to proceed."
- Read each combobox's selected value back from its container's `innerText` before submitting. Optional demographic questions can be left blank; required ones get the decline option.
- Decline the "Autofill my application" / MyGreenhouse prompt.
- Success: page title "Thank you for applying".
- **Security code:** some employers (Stripe is the common one) ask for an emailed 8-character code at submit. That is a hard stop; record "Filled, awaiting code" and leave it for the owner.

## Ashby

- Application URL: `https://jobs.ashbyhq.com/{org}/{job_id}/application`.
- List the fields: `[...document.querySelectorAll('[class*=_fieldEntry]')].map(f=>f.innerText)`.
- Upload the CV to the file input labelled "Resume" (not the autofill box), wait three seconds, then fill text fields with the native setter, finding each field by its label text.
- **Yes/No buttons:** `button.click()`, then confirm the button's class contains `_active_`.
- **Radio groups** (sponsorship wording, EEO): find the label by text, click its input, confirm `checked`.
- **Location:** click the combobox twice, type the city, wait two seconds, then click the exact option (for example "Springfield, Illinois, United States") from `find`.
- After submit, look for "successfully submitted" or "Your form needs corrections". An application-limit or reapply-limit message is a permanent blocker for that company until the date it gives.
- The first Submit click sometimes does nothing; click again by coordinates.
- Watch for questions that disqualify or require personal stories you do not have (domain-ownership checklists, "tell us about a time you..." with specifics not on the CV). If the honest answer is "none", leave the role for the owner.

## Lever

- Application URL: `https://jobs.lever.co/{org}/{job_id}/apply`. Plain HTML inputs; the native setter works. Many Lever forms include an hCaptcha; if it appears, stop.

## Workable

- Application URL: `https://apply.workable.com/{org}/j/{shortcode}/apply/`.
- Inputs have stable `name` attributes (`firstname`, `email`, `phone`, `address`, and `QA_<id>` for questions). Set text with the native setter.
- **Yes/No radios:** dispatch a click on the radio's enclosing label (`label.dispatchEvent(new MouseEvent('click',{bubbles:true}))`); clicking the input directly may not register.
- Success URL ends in `?success` with "Your application has been submitted successfully."

## Kula (careers.kula.ai)

- The "Apply for this position" button opens the form; inputs have `name` attributes such as `info.first_name`.
- **Phone:** click the phone box by screenshot coordinates and type the digits; the native setter does not work there.
- **Address:** a city search box; type the city and click the suggested option.
- "Preferred Location" is a select; click it, then click the option by coordinates (typing may pick the wrong one).
- Cover letter is file-only.
- Success URL contains `applySuccess=true`.

## JazzHR (applytojob.com), BambooHR, Rippling, Paylocity

- Usually simple HTML forms. JazzHR often includes a "Human Check" (CAPTCHA): stop and leave the role for the owner.

## Account-portal systems

Workday, iCIMS, Taleo, Eightfold, SuccessFactors, Oracle Recruiting, Phenom and Google careers require a candidate account or sign-in. Do not create one. Record one tracker row per company with the direct link.

## Questions that always go to the owner

- Citizenship, permanent residency, "U.S. person" / ITAR / export-control status, security clearance (unless the profile gives the answer).
- "Did you use AI to write this?" or "I certify I wrote this without AI" when that is not true.
- Required exercises, take-home links or portfolio artifacts only the owner can produce.
- Essays that need personal stories not on the CV or in the profile's career facts.
