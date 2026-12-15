# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd204', 'big_group_booking', 'B', 'balcony', 'ഷെയർഡ് ബോട്ട് ആണോ?\nബുക്കിംഗിന് മുൻപ് അറിയണം', [('A', 'wide', 'വിവേക്, ഞങ്ങൾ ഒരു ഗ്രൂപ്പായി പോകുമ്പോൾ ബോട്ട് ഞങ്ങൾക്ക് മാത്രമായി കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, അത് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഷെയർഡ് ബോട്ട് ആണെങ്കിൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'മറ്റു അപരിചിതർ കൂടി ആ ബോട്ടിൽ ഉണ്ടായേക്കാം, അത് നിങ്ങളുടെ സ്വകാര്യതയെ ബാധിക്കും.'), ('V', 'V', 'ബോട്ട് ഫുൾ നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമാണോ എന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ശരിയാണ്, പ്രൈവറ്റ് ബോട്ട് തന്നെ വേണമെന്ന് ഉറപ്പിക്കണം.')],
 'പ്രൈവറ്റ് ബോട്ട് ആണെന്ന്\nഉറപ്പ് വരുത്തുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഗ്രൂപ്പിന് മാത്രമായി ഒരു ബോട്ട് വേണമെങ്കിൽ അത് പ്രൈവറ്റ് ബോട്ട് ആണെന്ന് ഉറപ്പുവരുത്തുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Confirm if the boat is private for your group or shared with others. Get it in writing on WhatsApp. Any questions?',
 cap_mg='Private boat aano shared aano ennu munpe chodikkaan marakkalle. Ninkalkku enthenkilum doubt undo?')
