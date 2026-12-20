# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd327', 'veg_family', 'B', 'balcony', 'ബോട്ടിലെ ഫുഡ് ചോദിക്കാൻ ഇത് ചെയ്യുക', [('A', 'wide', 'വിവേക്, ബോട്ടിലെ ഫുഡ് ചോദിക്കാൻ ഇത് ചെയ്യുക എന്ന് പറഞ്ഞാൽ?'), ('V', 'V', 'അമ്മൂ, വാട്ട്സാപ്പിൽ മെനു ചോദിച്ച് ലിസ്റ്റ് വാങ്ങുക.'), ('A', 'A', 'അത് ഉറപ്പായും കിട്ടുമോ?'), ('V', 'wide', 'ബോട്ട് അനുസരിച്ച് മെനു മാറാറുണ്ട്.'), ('V', 'V', 'എഴുതി വാങ്ങി സൂക്ഷിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ മെനു ചോദിക്കാം.')],
 'ഫുഡ് വിവരങ്ങൾ\nവാട്ട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഫുഡ് വിവരങ്ങൾ എങ്ങനെ ചോദിച്ചറിയാം? വാട്ട്സാപ്പ് വഴി മെനു വാങ്ങുന്നതിന്റെ പ്രയോജനം.',
 cap_en='How to get food details for your houseboat trip. Always ask for the menu on WhatsApp.',
 cap_mg='Boat-il food details engane edukkum? WhatsApp vazhi menu chothichu vanguka.')
