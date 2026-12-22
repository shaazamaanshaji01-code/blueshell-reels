# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld325', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ ഇറങ്ങി ഉടൻ\nബോട്ടിലേക്ക് പോകാമോ?', [('A', 'wide', 'ദിനേശേ, ട്രെയിൻ ആലപ്പുഴയിൽ എത്തിയ ഉടനെ ഹൗസ്ബോട്ടിലേക്ക് കയറാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, ചെക്ക് ഇൻ സമയം നോക്കണം, സാധാരണ ഉച്ചയ്ക്കാണ് ബോട്ട് തുടങ്ങുന്നത്.'), ('A', 'A', 'രാവിലെ എത്തിയാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ലഗ്ഗേജ് സൂക്ഷിക്കാനും വിശ്രമിക്കാനും ഒരു സ്റ്റേ നേരത്തെ നോക്കുന്നത് നല്ലതാണ്.'), ('V', 'V', 'ഓരോ ബോട്ടിനും സമയം വ്യത്യാസമുണ്ടാകും, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'അപ്പോൾ സമയത്തിന് അനുസരിച്ച് പ്ലാൻ മാറ്റേണ്ടി വരും.')],
 'ചെക്ക് ഇൻ സമയം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ട്രെയിൻ മാർഗ്ഗം ആലപ്പുഴയിൽ എത്തുന്നവർ ബോട്ട് ചെക്ക് ഇൻ സമയം പ്രത്യേകം ശ്രദ്ധിക്കണം. ലഗ്ഗേജ് ഉണ്ടെങ്കിൽ പ്ലാനിംഗിൽ മാറ്റം വരുത്താം. കൂടുതൽ അറിയാൻ പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Arriving by train? Check the boat's check-in time before heading to the jetty. Plan your luggage and rest accordingly.",
 cap_mg='Train-il varunnavar check-in time shradhikkanam. Timing WhatsApp-il chodichu urappu varuthuka.')

duo('pld327', 'out_of_state', 'A', 'balcony', 'മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ\nആലപ്പുഴ പ്ലാൻ ചെയ്യേണ്ടത്', [('A', 'wide', 'വിവേക്, ബാംഗ്ലൂരിൽ നിന്ന് വരുമ്പോൾ ബോട്ട് യാത്ര എങ്ങനെയാണ് സെറ്റ് ചെയ്യുക?'), ('V', 'V', 'അമ്മൂ, ആദ്യം തന്നെ എത്തുന്ന സമയം നോക്കി ബോട്ട് ടൈമിംഗ് ഉറപ്പിക്കണം.'), ('A', 'A', 'എസി സമയം എങ്ങനെയാണ് അറിയുക?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും എസി വർക്ക് ചെയ്യുന്ന സമയം വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'അത് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കണം.'), ('A', 'wide', 'എങ്കിൽ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അത് കൂടി ചോദിക്കാം.')],
 'എസി സമയം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് ആലപ്പുഴയിലേക്ക് വരുന്നവർ എസി സമയത്തെ കുറിച്ച് മുൻകൂട്ടി ചോദിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en="Coming from other states to Alleppey? Don't forget to confirm the AC timings before booking your houseboat.",
 cap_mg='Purathu ninnu varunnavar AC timing chothichu manassilaakkanam. Booking-nu mumbu ithu urappu varuthu.')

