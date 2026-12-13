# shoot: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd121', 'content_creator', 'B', 'veranda', 'ഷൂട്ട് ബോട്ട് ബുക്കിംഗിൽ മാറ്റം വരുമോ?', [('A', 'wide', 'ബാലാ, ഞാൻ കണ്ടന്റ് ഷൂട്ടിന് വേണ്ടി വന്നതാണ്, പക്ഷെ വിചാരിച്ച പോലെ റൂട്ട് കിട്ടിയില്ല.'), ('V', 'V', 'ശാന്തേ, റൂട്ടും സമയവും ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ റൂട്ട് വാട്ട്സ്ആപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ കയ്യിലുണ്ടെങ്കിൽ ഷൂട്ട് എളുപ്പമാകും.')],
 'റൂട്ട് നേരത്തെ\nചോദിച്ചുറപ്പിക്കൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='കണ്ടന്റ് ഷൂട്ടിനായി ആലപ്പുഴ ബോട്ട് ഹൗസ് തിരഞ്ഞെടുക്കുമ്പോൾ റൂട്ടിനെക്കുറിച്ച് കൃത്യമായി ചോദിക്കുക. മാറ്റങ്ങൾ വരാൻ സാധ്യതയുള്ളതിനാൽ വാട്ട്സ്ആപ്പിൽ കൺഫേം ചെയ്യുക. ഷൂട്ട് പ്ലാൻ ഉണ്ടോ?',
 cap_en='Ask clearly about the route when choosing an Alleppey boat house for content creation. Confirm everything via WhatsApp. Do you have a shoot plan?',
 cap_mg='Content shoot-inu Alleppey boat house thiranjedukkumbol route-ine kurichu chodikkuka. WhatsApp-il confirm cheyyunnath nallathaanu. Shoot plan undo?')

duo('shd122', 'prewedding', 'A', 'houseboat', 'ഷൂട്ടിന് മുൻപ് എന്തൊക്കെ ചോദിക്കണം?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ ഷൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, ലൈഫ് ജാക്കറ്റ്, ബോഡിംഗിനുള്ള സൗകര്യം എന്നിവ ഉറപ്പാക്കണം.'), ('A', 'A', 'പ്രായമായവർ ഉണ്ടെങ്കിൽ അവർക്ക് കയറാനുള്ള എളുപ്പവും ചോദിക്കാം.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ ഷൂട്ട് ചെയ്യുന്ന ഫ്രണ്ടിന് അയച്ചു കൊടുക്കൂ.')],
 'ഷൂട്ട് ചെയ്യുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന്', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ ഷൂട്ട് പ്ലാൻ ചെയ്യുന്നവർ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. സുരക്ഷാ ക്രമീകരണങ്ങളെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Essential tips for those planning a shoot in Alleppey. Don't forget to ask about safety arrangements. Send this to your friend.",
 cap_mg='Alleppey-il shoot plan cheyyunnavar nirbandhamayum arinjirikkanam. Safety arrangements chodikkaan marakkaruthu. Ee vivaram ningalude suhruthinu ayachu kodukkuka.')

