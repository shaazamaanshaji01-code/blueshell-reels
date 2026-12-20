# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd312', 'kids_food', 'B', 'jetty', 'കുട്ടികൾക്കും മുതിർന്നവർക്കും \nഎരിവ് കുറഞ്ഞ ഭക്ഷണമോ?', [('A', 'wide', 'അജ്മലേ, ബോട്ടിലെ ഭക്ഷണം കുട്ടികൾക്ക് കഴിക്കാൻ പറ്റിയതാണോ?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ കേരള സ്റ്റൈൽ എരിവുള്ള ഭക്ഷണമാണ് ബോട്ടിൽ ഉണ്ടാകാറുള്ളത്.'), ('A', 'A', 'അപ്പോൾ കുട്ടികൾക്കും പ്രായമായവർക്കും എന്ത് ചെയ്യും?'), ('V', 'wide', 'നിങ്ങൾക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് നേരത്തെ ആവശ്യപ്പെടാം.'), ('V', 'V', 'കുട്ടികൾക്കായി പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ അതും ചോദിക്കാവുന്നതാണ്.'), ('A', 'wide', 'അത് നന്നായി, എങ്കിൽ വീട്ടിലെ എല്ലാവർക്കും ധൈര്യമായി വരാം.')],
 'എരിവ് കുറയ്ക്കാൻ \nനേരത്തെ അറിയിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ഭക്ഷണത്തെക്കുറിച്ച് ആശങ്ക വേണ്ട. എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെങ്കിൽ അത് നേരത്തെ ആവശ്യപ്പെടുക.',
 cap_en='Traveling with kids or elders? You can request mild or less spicy food on the houseboat. Just inform the operator in advance.',
 cap_mg='Kuttikalkkum ammachikkum spicy food prashnam aano? Erivu kuracha food venam ennu munkootti parayaam.')

duo('fdt313', 'veg_family', 'B', 'office', '3 കാര്യം: വെജ് \nഭക്ഷണം അറിയാൻ', [('A', 'wide', 'രാഹുലേ, വെജിറ്റേറിയൻ ഫാമിലിക്ക് ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ഒന്ന്, ബുക്കിംഗ് സമയത്ത് തന്നെ വെജിറ്റേറിയൻ മെനു ആവശ്യപ്പെടുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഏതൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെടുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'V', 'മൂന്ന്, പാൽ അല്ലെങ്കിൽ തൈര് പോലുള്ള പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ അത് നേരത്തെ പറയുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ യാത്ര സമാധാനമായിരിക്കും.')],
 'വെജ് ഡീറ്റെയിൽസ് \nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ ഭക്ഷണത്തെക്കുറിച്ച് ആശങ്കയുള്ളവർ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. പ്ലാനിംഗ് കൃത്യമായാൽ യാത്ര സുഖകരമാക്കാം.',
 cap_en='3 tips for vegetarians planning a houseboat trip. Always confirm your menu in writing and mention special requests early. Have you tried Kerala veg meals?',
 cap_mg='Veg food ishtapidunnavar ee 3 karyangal sradhikkuka. Booking samayathu thanne ellam urappaakkoo.')

