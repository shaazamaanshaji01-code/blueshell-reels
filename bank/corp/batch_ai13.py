# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd058', 'client_hosting', 'B', 'jetty', 'ക്ലയന്റിനൊപ്പമുള്ള യാത്രയിൽ\nആളുകൾ ആശയക്കുഴപ്പത്തിലാകാറുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, സിംഗിൾ കോൺടാക്റ്റ് ആരാണെന്ന് അറിയാമോ?'), ('V', 'V', 'ഫാത്തിമാ, ആരുമായി സംസാരിക്കണം എന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ഒറ്റ കോൺടാക്റ്റ് വെക്കുന്നത് എളുപ്പമാണ്'), ('V', 'wide', 'ഒരു ആൾ മാത്രം സംസാരിക്കുക')],
 'സിംഗിൾ കോൺടാക്റ്റ്\nതീരുമാനിക്കുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റ് യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരു സിംഗിൾ കോൺടാക്റ്റ് വെക്കുക. എല്ലാ കാര്യങ്ങളും ഒരാൾ മാത്രം സംസാരിക്കുക.',
 cap_en='Keep a single contact person for client trips to avoid confusion. Let only one person coordinate.',
 cap_mg='Client yatrayil ashayakkuzhappam ozhivakkan oru single contact vekkuka. Ella karyangalum oral mathram samsarikku.')

duo('cpt059', 'offsite_day', 'A', 'balcony', '3 കാര്യം:\nഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'വിവേക്, ദിവസം വേണോ രാത്രി വേണോ?'), ('V', 'V', 'അമ്മൂ, ഇത് നേരത്തെ തീരുമാനിക്കാറുണ്ടോ?'), ('A', 'A', 'സമയം വളരെ പ്രധാനമാണ്'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക')],
 'ഓഫ്സൈറ്റ് പ്ലാൻ\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. പകലാണോ രാത്രിയാണോ എന്ന് തീരുമാനിക്കുക. സമയം കൃത്യമായി പാലിക്കുക.',
 cap_en='3 things for planning an offsite day. Decide day or night. Manage your time properly.',
 cap_mg='Offsite day plan cheyumbol 3 karyam sradhikkuka. Pakalanoo rathriyanoo ennu thirumanikkuka. Samayam krithyamayirikkanam.')
