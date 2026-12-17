# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd223', 'hr_planner', 'B', 'houseboat', 'ടീം യാത്രയിൽ ആഹാര ആവശ്യങ്ങൾ എങ്ങനെ?', [('A', 'wide', 'ബൈജൂ, ടീം യാത്രയിൽ ആഹാര ആവശ്യങ്ങൾ എങ്ങനെ?'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകളുടെ ഇഷ്ടങ്ങളും പ്രത്യേക ആവശ്യങ്ങളും മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'എപ്പോഴാണ് പറയാേണ്ടത്?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ മെനു വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'ഇത് അവസാന നിമിഷത്തെ ബുദ്ധിമുട്ട് ഒഴിവാക്കും.'), ('A', 'wide', 'ഞാൻ ലിസ്റ്റ് തയ്യാറാക്കി അയക്കാം.')],
 'ആഹാര വിവരങ്ങൾ\nമുൻകൂട്ടി പറയുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം യാത്രകളിൽ ആഹാര സംബന്ധമായ ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയുക. മെനുവിനെക്കുറിച്ച് ചോദിച്ച് ഉറപ്പുവരുത്തുക.',
 cap_en='Mention food preferences in advance for team trips and confirm the menu details.',
 cap_mg='Team trips-il food preferences mumbae parayuka. Menu details confirm cheyyuka.')

