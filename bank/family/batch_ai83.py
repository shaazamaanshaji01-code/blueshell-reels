# family: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd340', 'kids_small', 'A', 'houseboat', 'Kuttikalumayi ഹൗസ്\u200cബോട്ട് safe ആണോ?', [('A', 'wide', 'ബൈജൂ, ഞാൻ കുട്ടികളോടൊപ്പം ഹൗസ്\u200cബോട്ട് ബുക്ക് ചെയ്യാൻ ആലോചിക്കുന്നു, സുരക്ഷയേറിയതാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ അംഗങ്ങൾക്കും, കുട്ടികളുടേയും, ലൈഫ് ജാക്കറ്റ് നൽകണം.'), ('A', 'A', 'പിന്നെ, അവർ ഡെക്കിൽ എന്തു ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'കുട്ടികളെ അതിരുകൾക്കും മുകളിലെ ഡെക്കിനും അടുത്തു നിരീക്ഷണം വേണം; ഇല്ലാത്ത പക്ഷം അപകടം.'), ('V', 'V', 'വാട്ട്സ്ആപ്പ്‑ൽ ലൈഫ് ജാക്കറ്റിന്റെ സൈസ്, വിതരണം എന്നിവ എഴുതിച്ച് ഉറപ്പാക്കൂ.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ഓപ്പറേറ്റർക്ക് ലൈഫ് ജാക്കറ്റ് വിശദാംശം ചോദിക്കും.')],
 'സുരക്ഷ ഇല്ലാതെ സഞ്ചാരം ഇല്ല\nലൈഫ് ജാക്കറ്റ് ആദ്യ ചുവടു', topics.CTAS['family'][0], theme='faq',
 cap_ml='Alleppey ഹൗസ്\u200cബോട്ട് കുടുംബം കുട്ടികളോടെ സേഫ്. ലൈഫ് ജാക്കറ്റ് ഉറപ്പാക്കണം. നിങ്ങൾക്ക് മറ്റെന്ത് അറിയണം?',
 cap_en='Safety first for kids on an Alleppey houseboat. Ensure life jackets. What else do you want to know?',
 cap_mg='Alleppey houseboat family kids safe. Life jacket confirm cheyyuka. Enthanu next question?')
