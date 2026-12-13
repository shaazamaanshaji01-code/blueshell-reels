# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht100', 'family_photos', 'B', 'jetty', '3 കാര്യം: ഫാമിലി ഫോട്ടോ ഷൂട്ട്', [('A', 'wide', 'അജ്മലേ, ഫാമിലി ഫോട്ടോ എടുക്കുമ്പോൾ ഡെക്കിൽ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഫാത്തിമാ, സുരക്ഷ ഉറപ്പാക്കാൻ എന്തൊക്കെ ചെയ്യണം?'), ('A', 'A', 'കുട്ടികളെയും മുതിർന്നവരെയും ശ്രദ്ധയോടെ നിർത്തുക.'), ('V', 'wide', 'സുരക്ഷിതമായ സ്ഥലങ്ങൾ തിരഞ്ഞെടുക്കുക.')],
 'സുരക്ഷയാണ് പ്രധാനം\nഎപ്പോഴും ശ്രദ്ധിക്കുക', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ഫാമിലി ഫോട്ടോ എടുക്കുമ്പോൾ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ഡെക്കിലെ സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം. കുട്ടികളെയും മുതിർന്നവരെയും അടുത്ത് നിരീക്ഷിക്കുക. നിങ്ങൾ ഫാമിലി ഫോട്ടോസ് എവിടെയാണ് എടുക്കാറുള്ളത്?',
 cap_en='Keep 3 things in mind during family photo shoots. Deck safety is very important. Always supervise kids and elders properly. Where do you usually take family pictures?',
 cap_mg='family photo edukkumbol 3 karyam shradhikkuka. deck safety aanu mukhyam. kuttikaleyum muthirnnavareyum shradhikkuka. ningal evide aanu photos edukkuka?')

duo('sht103', 'prewedding', 'A', 'homestay', '3 കാര്യം: ഷൂട്ട് അനുമതി', [('A', 'wide', 'ജോമോനേ, ബോட்டில் ഷൂട്ട് ചെയ്യാൻ അനുമതി വേണോ?'), ('V', 'V', 'ടീനേ, ഓരോ ദിവസവും നിയമങ്ങൾ വ്യത്യാസപ്പെടാമോ?'), ('A', 'A', 'വ്യവസ്ഥകൾ ചോദിച്ച് എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി അറിയുക.')],
 'ചോദിച്ച് വ്യക്തത വരുത്തുക\nയാത്ര ആസ്വദിക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ബോட்டில் ഷൂട്ട് ചെയ്യുമ്പോൾ 3 കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം. അനുമതിയും സമയവും ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. എല്ലാം കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കുക. നിങ്ങൾ ഈ രീതി പിന്തുടരാറുണ്ടോ?',
 cap_en='Know 3 things before shooting on a boat. Permissions and timings vary by boat and day. Always ask and get clear details. Do you follow this simple tip?',
 cap_mg='boat-il shoot cheyyumbol 3 karyam arinjirikkuka. anumatityum samayavum boat anusarichu maarum. ellam chodichu manassilakku. ningal ithu cheyyarundo?')

duo('shd104', 'content_creator', 'B', 'railway', 'കണ്ടന്റ് ഷൂട്ട് പ്ലാൻ മാറിപ്പോയോ?', [('A', 'wide', 'ദിനേശേ, പെട്ടെന്ന് പ്ലാൻ മാറ്റേണ്ടി വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഷീബേ, ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.'), ('A', 'A', 'ആവശ്യക്കാരായ കൂട്ടുകാരെ ഓർമ്മിപ്പിക്കൂ.'), ('V', 'wide', 'ഈ വിവരം അവരോട് ഷെയർ ചെയ്യൂ.')],
 'ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഷൂട്ട് പ്ലാനുകൾ പെട്ടെന്ന് മാറാൻ സാധ്യതയുണ്ട്. ഈ വിവരം അറിയേണ്ട ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ കൂട്ടുകാരിൽ ആർക്കാണ് ഇത് ആവശ്യമുള്ളത്? അവരെ മെൻഷൻ ചെയ്യൂ.',
 cap_en='Shoot plans can change quickly. Send this useful reel to that friend who needs it. Who among your friends is planning a shoot soon? Send this to them.',
 cap_mg='shoot plans pettennu maaram. ee vivaram arinjenda nalla snehithanu ithu send cheyyu. ningalude friends-il aarkku aanu ithu aavashyam? send it to them.')

