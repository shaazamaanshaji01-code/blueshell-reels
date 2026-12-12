# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd076', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി ദിവസത്തെ തീയതി?', [('A', 'wide', 'സുനിലേ, ഓഗസ്റ്റിലെ നെഹ്റു ട്രോഫി തീയതി മാറുമോ?'), ('V', 'V', 'പ്രിയേ, തീയതി വർഷം തോറും മാറാറുണ്ടോ?'), ('A', 'A', 'ഔദ്യോഗിക തീയതി പരിശോധിക്കണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം നോക്കി മനസ്സിലാക്കൂ.')],
 'തീയതി മാറാറുള്ളത്\nശ്രദ്ധിക്കുമല്ലോ', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളിയുടെ തീയതി ചിലപ്പോൾ മാറാം. ഔദ്യോഗിക വിവരങ്ങൾ നോക്കി മനസ്സിലാക്കുക. നിങ്ങൾ വള്ളംകളി കണ്ടിട്ടുണ്ടോ?',
 cap_en='Nehru Trophy boat race date can sometimes change. Check official information. Have you seen the boat race?',
 cap_mg='Nehru Trophy vallamkali thiyathi maarum. ഔദ്യോഗിക vivarangal nokki manasilaakkuka. Ningal vallamkali kandittundo?')
