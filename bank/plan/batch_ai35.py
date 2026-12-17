# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld169', 'out_of_state', 'A', 'beach', 'ഇത് നിന്റെ സുഹൃത്തിന് അയയ്ക്കൂ\nആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'നിഖിലേ, ഫ്രണ്ട്\u200cസ് ഒക്കെ കൂടി ആലപ്പുഴ വരുന്നുണ്ട്, എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന ലിമിറ്റ് ആദ്യം തന്നെ ചോദിക്കണം.'), ('A', 'A', 'പിന്നെ റൂട്ടും മറ്റു കാര്യങ്ങളും എങ്ങനെ അറിയും?'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക, അതാണ് ഏറ്റവും സുരക്ഷിതം.'), ('V', 'V', 'ഐഡി കാർഡും സൺസ്\u200cക്രീനും കരുതാൻ മറക്കരുത് എന്ന് അവരോട് പറയണം.'), ('A', 'wide', 'ശരിയാണ്, ഈ വിവരം ഞാൻ ഇപ്പോൾ തന്നെ അവർക്ക് അയച്ചു കൊടുക്കാം.')],
 'യാത്ര പോകുന്ന\nകൂട്ടുകാരന് അയയ്ക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്\u200cബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന ഒരു സുഹൃത്തുണ്ടോ? ഈ പ്രധാന വിവരങ്ങൾ അവർക്ക് ഷെയർ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Have a friend planning an Alleppey houseboat trip? Share these essential tips with them. Comment PLAN for more.',
 cap_mg='Alleppey houseboat yathra plan cheyyunna oru suhruthundo? Ee pradhana vivarangal avarkku share cheyyu. Comment PLAN for more.')

