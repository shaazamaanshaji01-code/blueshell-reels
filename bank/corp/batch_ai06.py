# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd019', 'hr_planner', 'A', 'office', 'ടീം ഔട്ടിംഗ് സമയം തെറ്റാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ടീം ഔട്ടിംഗിന് ആളെല്ലാം എവിടെ എത്തണം?'), ('V', 'V', 'നേഹേ, ബോർഡിംഗ് പോയിന്റ് മാറിപ്പോകുമോ?'), ('A', 'A', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും സമയവും ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങി കൺഫേം ചെയ്യുക.')],
 'കൃത്യമായ സമയം\nഅറിഞ്ഞിരിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ സഹായിക്കും. ഔദ്യോഗിക കാര്യങ്ങൾ വാട്ട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക. നിങ്ങളുടെ അടുത്ത ടീം ഔട്ടിംഗ് എപ്പോഴാണ്?',
 cap_en='Always confirm the exact boarding point and reporting time in writing on WhatsApp before your team outing. This prevents last-minute confusion and ensures smooth planning. When is your next team trip?',
 cap_mg='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്ട്സാപ്പിൽ കൺഫേം ചെയ്യുക. നിങ്ങളുടെ അടുത്ത ടീം ഔട്ടിംഗ് എപ്പോഴാണ്?')

duo('cpd021', 'client_hosting', 'A', 'houseboat', 'ക്ലയന്റിനെ ഒപ്പം കൂട്ടുന്ന യാത്രയാണോ?', [('A', 'wide', 'ബൈജൂ, യാത്രയിൽ പ്രത്യേക സെഷനുകൾ ഉണ്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ചർച്ചകൾക്ക് അനുയോജ്യമായ അന്തരീക്ഷം വേണം.'), ('A', 'A', 'ആവശ്യമായ മീറ്റിംഗ് സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nസമാധാനമായി യാത്ര ചെയ്യുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='പ്രധാനപ്പെട്ട ക്ലയന്റുകളെ ഒപ്പം കൂട്ടിയുള്ള യാത്രകളിൽ ആവശ്യമായ ക്രമീകരണങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക. ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് കൃത്യമായ ധാരണ ഉണ്ടാകുന്നത് നല്ലതാണ്. ഇത്തരം യാത്രകളിൽ നിങ്ങൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കാറുള്ളത്?',
 cap_en='Ask about specific arrangements and facilities in advance when hosting clients on a trip. Having a clear idea ensures a professional experience. What do you usually look out for on such trips?',
 cap_mg='ക്ലയന്റുകളെ ഒപ്പം കൂട്ടിയുള്ള യാത്രകളിൽ ആവശ്യമായ ക്രമീകരണങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക. ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് വ്യക്തമായ ധാരണ ഉണ്ടാക്കുക. ഇത്തരം യാത്രകളിൽ നിങ്ങൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കാറുള്ളത്?')

duo('cpd023', 'award_trip', 'A', 'jetty', 'അവാർഡ് വിനേഴ്സിനൊപ്പമുള്ള യാത്രയാണോ?', [('A', 'wide', 'അജ്മലേ, ഇൻവോയ്സ് ആവശ്യമുണ്ടോ എന്ന് പറയണം.'), ('V', 'V', 'ഫാത്തിമാ, ബില്ലിംഗ് വിവരങ്ങൾ മുൻകൂട്ടി നൽകുക.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി സംസാരിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും രേഖയായി സൂക്ഷിക്കുക.')],
 'ബില്ലിംഗ് വിവരങ്ങൾ\nമുൻകൂട്ടി പറയുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='അവാർഡ് വിനേഴ്സിനൊപ്പമുള്ള യാത്രകൾക്ക് ഇൻവോയ്സ് ആവശ്യമുണ്ടെങ്കിൽ അത് മുൻകൂട്ടി പറയുക. ബില്ലിംഗ് സംബന്ധമായ കാര്യങ്ങൾ കൃത്യമായി സംസാരിച്ച് ഉറപ്പാക്കണം. ഇത്തരം കാര്യങ്ങൾ വാട്ട്സാപ്പിൽ സംസാരിക്കുന്നത് സുരക്ഷിതമാണ്. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Mention in advance if you need an invoice for award winner trips. Clear out all billing details beforehand and keep them in writing. Send this to a friend who needs to know this.',
 cap_mg='അവാർഡ് വിനേഴ്സിനൊപ്പമുള്ള യാത്രകൾക്ക് ഇൻവോയ്സ് ആവശ്യമുണ്ടെങ്കിൽ അത് മുൻകൂട്ടി പറയുക. ബില്ലിംഗ് സംബന്ധമായ കാര്യങ്ങൾ കൃത്യമായി സംസാരിച്ച് ഉറപ്പാക്കണം. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
