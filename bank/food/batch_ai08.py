# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd039', 'kids_food', 'A', 'canal', 'കുട്ടിക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണോ?', [('A', 'wide', 'സുനിലേ, കുട്ടിക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണോ?'), ('V', 'V', 'പ്രിയേ, പിന്നെ എന്ത് ചെയ്യും?'), ('A', 'A', 'കുട്ടികളുടെ ഭക്ഷണത്തിന്റെ കാര്യം മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമായി പറയാൻ ശ്രദ്ധിക്കുക.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി പറയുക.', topics.CTAS['food'][0], theme='new',
 cap_ml='കുട്ടികൾക്കൊപ്പമാണ് യാത്രയെങ്കിൽ എരിവില്ലാത്ത ഭക്ഷണത്തെക്കുറിച്ച് ബോട്ടുകാരുമായി മുൻകൂട്ടി സംസാരിക്കുക.',
 cap_en='Traveling with kids? Discuss their food requirements and spice levels in advance with the operator.',
 cap_mg='Kuttikalokkanamanu yathrayengil erivillatha khabhanathhekkurichu munkootti samsarikkukka.')

duo('fdd041', 'first_kerala_meal', 'B', 'ferry', 'കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'ടോണീ, കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'മീരേ, എന്തൊക്കെയാണ് ലഭിക്കുക?'), ('A', 'A', 'ചോറും കറികളും സാധാരണയായി ലഭിക്കാറുണ്ട്.'), ('V', 'wide', 'എന്നാൽ മെനു ബോട്ടുകൾ അനുസരിച്ച് മാറും.')],
 'മെനു വിവരങ്ങൾ\nചോദിച്ചു മനസ്സിലാക്കുക.', topics.CTAS['food'][0], theme='faq',
 cap_ml='കേരളീയ ശൈലിയിലുള്ള ഊണ് പരമ്പരാഗതമായി ലഭിക്കാറുണ്ട്. എങ്കിലും ഓരോ ബോട്ടിന്റെയും മെനു വ്യത്യാസപ്പെടാം.',
 cap_en='Traditional Kerala meals are a highlight, but remember that menus vary across different boats.',
 cap_mg='Kerala style oon paramparyamayi labhikkarund. Engilum ella bottilum orupole aakanamennilla.')

duo('fdd043', 'seafood_lover', 'B', 'balcony', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന്', [('A', 'wide', 'വിവേക്, കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന്'), ('V', 'V', 'അമ്മൂ, ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?'), ('A', 'A', 'മീൻ കറിയും ഫ്രൈയും കഴിക്കാൻ പോകുന്ന കൂട്ടുകാരന്.'), ('V', 'wide', 'ഇത് ഉടൻ അയച്ചു കൊടുക്കൂ കൂട്ടുകാരാ.')],
 'ഈ റീൽ കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ.', topics.CTAS['food'][0], theme='crm',
 cap_ml='അലപ്പുഴ യാത്ര പോകുന്ന നിങ്ങളുടെ മീൻ പ്രേമിയായ സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who loves seafood and is planning an Alleppey trip soon.',
 cap_mg='Alleppey yathra povaanulla friendin ee reel ayachu kodukkuka.')

