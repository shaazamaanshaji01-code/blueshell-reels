# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd157', 'hr_planner', 'B', 'veranda', 'ടീം ഔട്ടിംഗിൽ ആഹാര ആവശ്യങ്ങൾ പറഞ്ഞോ?', [('A', 'wide', 'ബാലാ, ടീം ഔട്ടിംഗ് മെനു എല്ലാവർക്കും ഇഷ്ടപ്പെടുമോ?'), ('V', 'V', 'ശാന്തേ, ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയാറുണ്ടോ?'), ('A', 'A', 'ഓരോരുത്തരുടെയും ആഹാര മുൻഗണനകൾ ചോദിക്കുക.'), ('V', 'wide', 'മെനു വിവരങ്ങൾ കൃത്യമായി വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ആഹാര ആവശ്യങ്ങൾ\nമുൻകൂട്ടി സംസാരിക്കുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ഔട്ടിംഗിന് പോകുമ്പോൾ ആഹാര ആവശ്യങ്ങളും പ്രത്യേക നിർദ്ദേശങ്ങളും മുൻകൂട്ടി പറയേണ്ടതുണ്ട്. ഇത് യാത്ര സുഖകരമാക്കാൻ സഹായിക്കും.',
 cap_en='Did you communicate special food requirements for your team outing? Clarify the menu details well in advance.',
 cap_mg='Team outing-nu food requirements munpe parayanam. Menu details whatsapp-il vaanguka.')

