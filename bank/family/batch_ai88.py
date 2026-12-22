# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd362', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ഹൗസ്ബോട്ടിലേക്ക് നടന്നു\nകയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൂട്ടി ആലപ്പുഴയിൽ വരുന്നുണ്ട്, ബോട്ട് ജെട്ടിയിൽ നിന്ന് കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് എങ്ങനെയാണെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'അവിടെ സ്റ്റെപ്പുകൾ ഉണ്ടാവുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും കയറാനുള്ള സൗകര്യം വ്യത്യാസപ്പെട്ടിരിക്കും, ചിലതിൽ ചെറിയ പടികൾ ഉണ്ടാകും.'), ('V', 'V', 'അമ്മച്ചിക്ക് കയറാൻ സഹായം വേണോ അതോ റാംപ് ഉണ്ടോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'എന്നാൽ ശരി, ഏത് ബോട്ട് ആണെങ്കിലും ഇക്കാര്യം ആദ്യം തന്നെ ചോദിക്കാം.')],
 'ബോർഡിംഗ് സൗകര്യം\nനേരത്തെ ചോദിക്കുക', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് സൗകര്യങ്ങൾ ചോദിച്ചറിയണം. ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള അകലം കുറവാണോ എന്ന് ഉറപ്പാക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Check boarding facilities before planning an Alleppey houseboat trip with elders. Ask about the gap between the jetty and the boat. Have you checked this for your next trip?',
 cap_mg='Prayamayavarumayi Alleppey houseboat yathra plan cheyyumpol boarding soukaryangal chodichu ariyanam. Jetty-yum boat-um thammil ulla gap kuravanonnu urappakkuka. Ningalude doubts comment cheyyoo.')
