# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd110', 'offsite_day', 'A', 'houseboat', 'ടീം ഔട്ടിംഗിൽ ആളുകളുടെ എണ്ണം പ്രധാനമോ?', [('A', 'wide', 'ബൈജൂ, യാത്രയ്ക്ക് വരുന്ന ആളുകളുടെ കൃത്യമായ'), ('V', 'V', 'ലക്ഷ്മീ, എണ്ണം മുൻകൂട്ടി പറഞ്ഞു നൽകുക.'), ('A', 'A', 'ഭക്ഷണ ആവശ്യങ്ങളും സേഷനുകളും'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ സംസാരിക്കണം.')],
 'കൃത്യമായ കണക്ക്\nയാത്ര എളുപ്പം', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിന് വരുന്നവരുടെ കൃത്യമായ എണ്ണം നൽകുക. ഭക്ഷണ ആവശ്യങ്ങളും ബോർഡിൽ എന്തെങ്കിലും സെഷനുകൾ ഉണ്ടെങ്കിൽ അതും നേരത്തെ പറയാം. നിങ്ങളുടെ ടീമിനൊപ്പം ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='Headcount, food needs, and any session plans must be shared in advance. Get all details in writing. Send this to your team lead.',
 cap_mg='Aalukude ennam, food needs, sessions enniva munkootti parayanam. Details WhatsApp-il urappu varuthuka. Ithu ningalude team lead-inu send cheyyu.')
