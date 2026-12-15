# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld151', 'airport_arrival', 'A', 'hotellobby', 'കൊച്ചി എയർപോർട്ടിൽ നിന്നും\nആലപ്പുഴയിലേക്ക് പോകുന്നത് എങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, കൊച്ചി എയർപോർട്ടിൽ ഇറങ്ങിയാൽ നേരെ ആലപ്പുഴയിലേക്ക് പോകാൻ എളുപ്പവഴിയുണ്ടോ?'), ('V', 'V', 'നീതൂ, എയർപോർട്ടിൽ നിന്ന് ഏകദേശം എൺപത്തിയഞ്ച് കിലോമീറ്റർ ദൂരമുണ്ട് ആലപ്പുഴയ്ക്ക്.'), ('A', 'A', 'അപ്പോൾ ടാക്സി എടുത്താൽ നേരെ ബോട്ട് ജെട്ടിയിലേക്ക് എത്താൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, പക്ഷെ റോഡിലെ ട്രാഫിക് അനുസരിച്ച് സമയം മാറിക്കൊണ്ടിരിക്കും.'), ('V', 'V', 'ബോട്ട് പുറപ്പെടുന്ന സമയം വാട്സാപ്പിൽ എഴുതി വാങ്ങി നേരത്തെ എത്താൻ പ്ലാൻ ചെയ്യണം.'), ('A', 'wide', 'എങ്കിൽ ലഗ്ഗേജ് ഒക്കെ വെക്കാൻ ഒരു റൂം കൂടി എടുക്കുന്നതാണ് നല്ലത് അല്ലെ?')],
 'യാത്രയ്ക്ക് മുൻപ് സമയം\nകൃത്യമായി ചോദിച്ചറിയൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='കൊച്ചി എയർപോർട്ടിൽ നിന്നും ആലപ്പുഴയിലേക്കുള്ള യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ. നിങ്ങൾ ആലപ്പുഴയിലേക്ക് വരുന്നുണ്ടോ?',
 cap_en='Planning your trip from Kochi airport to Alleppey houseboat? Make sure to check the travel time and confirm boarding details on WhatsApp. Are you visiting Alleppey soon?',
 cap_mg='Kochi airport-il ninnu Alleppey engane pokaam? Houseboat boarding time munpe chodichu ariyanam. Ningal Alleppey-ileku varunnundo?')
