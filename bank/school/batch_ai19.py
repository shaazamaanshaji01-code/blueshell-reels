# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct079', 'pta_planner', 'A', 'office', '3 കാര്യം: പിടിഎ ട്രിപ്പിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, ട്രിപ്പ് പോകുമ്പോൾ പ്രധാനമായും മൂന്ന് കാര്യം വേണം.'), ('V', 'V', 'നേഹേ, അത് എന്തൊക്കെയാണെന്ന് അറിയാമോ?'), ('A', 'A', 'എണ്ണം, സുരക്ഷ, ബോർഡിങ് സമയം എന്നിവ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'പിടിഎ ട്രിപ്പുകൾക്ക്\nഈ മൂന്ന് കാര്യം വേണം', topics.CTAS['school'][0], theme='tip',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർമ്മയിൽ വെക്കുക. സുരക്ഷയും സമയവും വളരെ പ്രധാനമാണ്. പിടിഎ മീറ്റിംഗിൽ ഇത് ചർച്ച ചെയ്തോ?',
 cap_en='Remember these three things when planning a PTA trip. Safety and timing are very important. Did you discuss this in the PTA meeting?',
 cap_mg='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർമ്മയിൽ വെക്കുക. സുരക്ഷയും സമയവും വളരെ പ്രധാനമാണ്. പിടിഎ മീറ്റിംഗിൽ ഇത് ചർച്ച ചെയ്തോ?')

duo('scd082', 'school_teacher', 'A', 'houseboat', 'സ്കൂൾ കുട്ടികളുടെ എണ്ണം മാറിയാൽ എന്ത്?', [('A', 'wide', 'ബൈജൂ, കുട്ടികളുടെ എണ്ണത്തിൽ അവസാന നിമിഷം മാറ്റം വന്നാൽ?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ബുദ്ധിമുട്ടാകുമോ?'), ('A', 'A', 'എണ്ണം കൃത്യമായി പറഞ്ഞുറപ്പിക്കുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങ്.')],
 'എണ്ണം കൃത്യമായാൽ\nയാത്ര എളുപ്പമാകും', topics.CTAS['school'][0], theme='crm',
 cap_ml='സ്കൂൾ ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം കൃത്യമായി പറയേണ്ടത് ആവശ്യമാണ്. അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='It is necessary to state the exact number of students for a school trip. This helps avoid last-minute confusion. Send this to that friend who is planning a trip.',
 cap_mg='സ്കൂൾ ട്രിപ്പിൽ കുട്ടികളുടെ എണ്ണം കൃത്യമായി പറയേണ്ടത് ആവശ്യമാണ്. അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
