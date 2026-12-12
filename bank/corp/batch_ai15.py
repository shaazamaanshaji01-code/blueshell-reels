# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd065', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് യാത്രയിൽ ആശയക്കുഴപ്പം?', [('A', 'wide', 'ജെയ്സൺ, ആരാണ് ഒപ്പമുള്ളത് എന്ന് നോക്കൂ.'), ('V', 'V', 'നീതൂ, ആഹാരം എന്തൊക്കെ വേണം?'), ('A', 'A', 'എല്ലാ വിവരവും മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തതയോടെ കാര്യങ്ങൾ ചെയ്യുക.')],
 'വ്യക്തതയോടെ\nകാര്യങ്ങൾ ചെയ്യുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റുമൊത്തുള്ള യാത്രയിൽ ചെറിയ കാര്യങ്ങൾ പോലും ശ്രദ്ധിക്കണം. ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് Partner-ന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Pay attention to small details when hosting clients. Avoid confusion by asking in advance. Send this to your business partner.',
 cap_mg='Clientumothulla yatrayil cheriya karyangal polum shraddikkanam. Avoid confusion. Send this to your business partner.')

duo('cpd067', 'award_trip', 'A', 'houseboat', 'അവാർഡ് ട്രിപ്പ് ഇൻവോイス വേണോ?', [('A', 'wide', 'ബൈജൂ, ബില്ലിംഗ് വിവരങ്ങൾ മുൻകൂട്ടി പറയുക.'), ('V', 'V', 'ലക്ഷ്മീ, ആരാണ് തുക നൽകുന്നത്?'), ('A', 'A', 'ഇൻവോイス ആവശ്യമുണ്ടോ എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'എല്ലാം എഴുതി\nവാങ്ങി സൂക്ഷിക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='അവാർഡ് യാത്രകളിൽ ഇൻവോイス സംബന്ധമായ കാര്യങ്ങൾ മുൻകൂട്ടി സംസാരിക്കണം. സംശയങ്ങൾ ഒഴിവാക്കാൻ ചോദിച്ചു മനസിലാക്കുക. ഈ വിവരം HR ടീമിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Discuss billing details in advance for award trips. Clarify doubts early. Send this to the HR team.',
 cap_mg='Award yatrakalil billing karyangal munkootti samsarikkanam. Clarify doubts early. Send this to the HR team.')

duo('cpt069', 'startup_team', 'A', 'veranda', '3 കാര്യം: കോർപ്പറേറ്റ് യാത്രയ്ക്ക്', [('A', 'wide', 'ബാലാ, ആളുകളുടെ കൃത്യമായ എണ്ണം നോക്കൂ.'), ('V', 'V', 'ശാന്തേ, ആഹാരത്തിന്റെ ആവശ്യങ്ങൾ പറയുക.'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റ് ഉറപ്പാക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരവും വാട്സാപ്പിൽ നേടുക.')],
 'എല്ലാ വിവരവും\nവാട്സാപ്പിൽ നേടുക', topics.CTAS['corp'][0], theme='tip',
 cap_ml='കോർപ്പറേറ്റ് യാത്രകൾ പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന ടിപ്പുകൾ. ബോട്ട് മാറുന്നതനുസരിച്ച് കാര്യങ്ങളും മാറാം. ഈ വിവരം നിങ്ങളുടെ സഹപ്രവർത്തകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important tips for planning corporate trips. Details vary by boat. Send this to your colleague.',
 cap_mg='Corporate yatrakal plan cheyyumboal arinjirikkenda tips. Details vary by boat. Send this to your colleague.')

