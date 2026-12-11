# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd073', 'college_friends', 'A', 'houseboat', 'കോളജ് കൂട്ടുകാർക്ക് പാട്ട് വെക്കാമോ?', [('A', 'wide', 'ബൈജൂ, കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ പാട്ട് വെക്കാൻ തോന്നും.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ സമയത്തും പാട്ട് വെക്കാൻ പറ്റുമോ?'), ('A', 'A', 'സംഗീത നിയമങ്ങൾ ഓരോ ബോട്ടിലും മാറും.'), ('V', 'wide', 'മ്യൂസിക് റൂൾസ് എന്താണെന്ന് ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'പാട്ട് വെക്കുന്ന നിയമങ്ങൾ\nവാട്സാപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ സംഗീതം ആസ്വദിക്കാൻ ആഗ്രഹിക്കാറുണ്ട്. എന്നാൽ പാട്ട് വെക്കുന്നതിൽ ചില നിബന്ധനകൾ ഉണ്ടാകാം. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Friends love music during get-togethers, but rules apply. Always check the music policy before your trip. Share this with your friends.',
 cap_mg='Koottukar othukudumbol sangeetham aswadikkan agrahikkunnu. Pakshe patt vekkunnathil niyamangal undakam. Ethu koottukarkk ayachu kodukku.')
