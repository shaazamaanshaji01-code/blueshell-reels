# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld288', 'train_arrival', 'B', 'jetty', 'ബോട്ട് റൂട്ട് മാറ്റുമോ?\nബുക്ക് ചെയ്യുമ്പോൾ ചോദിക്കൂ', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് യാത്രയിൽ എല്ലാ ബോട്ടും ഒരേ റൂട്ടിലാണോ പോകുന്നത്?'), ('V', 'V', 'ഫാത്തിമാ, അല്ല ഓരോ ബോട്ടിനും ഓരോ റൂട്ടും കാഴ്ചകളും വ്യത്യാസമുണ്ടാകും.'), ('A', 'A', 'അത് നമുക്ക് നേരത്തെ അറിയാൻ എന്താണ് വഴി?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് ഏതൊക്കെ സ്ഥലങ്ങൾ കാണിക്കുമെന്ന് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'ക്രൂയിസിങ് സമയം എത്രയാണെന്നും ഏതൊക്കെ കായലുകൾ കാണുമെന്നും എഴുതി വാങ്ങാം.'), ('A', 'wide', 'റൂട്ട് മുൻകൂട്ടി അറിഞ്ഞാൽ കാണേണ്ട കാഴ്ചകൾ മിസ്സ് ആകില്ലല്ലോ.')],
 'യാത്ര ചെയ്യേണ്ട റൂട്ട്\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് വളരെ പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് റൂട്ടിനെ കുറിച്ച് വ്യക്തമായി ചോദിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Routes vary for every houseboat in Alleppey. Always ask about the specific route before booking. Comment PLAN for details.',
 cap_mg='Boat route chodikkan marakkalle. Every boat has different routes and timings. Comment PLAN for details.')

duo('pld290', 'multi_day_kerala', 'A', 'office', 'ബുക്കിംഗിന് മുൻപ്\nവാട്സാപ്പിൽ ചോദിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോണിൽ സംസാരിച്ചാൽ മാത്രം മതിയോ?'), ('V', 'V', 'നേഹേ, പോരാ കാര്യങ്ങൾ എല്ലാം വാട്സാപ്പിൽ തന്നെ ചോദിച്ചു വാങ്ങണം.'), ('A', 'A', 'പ്രത്യേകിച്ച് എന്തൊക്കെയാണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ചെക്ക് ഇൻ സമയം ക്രൂയിസിങ് സമയം പിന്നെ മെനു എന്നിവ എഴുതി വാങ്ങാം.'), ('V', 'V', 'വാട്സാപ്പിൽ ഉണ്ടെങ്കിൽ പിന്നീട് തർക്കങ്ങൾ ഉണ്ടാകില്ലല്ലോ.'), ('A', 'wide', 'ശരിയാണ് ഇനി മുതൽ എല്ലാം എഴുതി തന്നെ ചോദിക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഉറപ്പിച്ചു വാങ്ങൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ സമയവും സൗകര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. ഇത് പിന്നീട് ഉണ്ടാകുന്ന ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Always get your houseboat booking details in writing via WhatsApp. Confirm timings and facilities to avoid issues. Comment PLAN for details.',
 cap_mg='Booking samayam ellam WhatsApp-il chodikku. Timings and facilities confirm cheyyan marakkalle. Comment PLAN for details.')

