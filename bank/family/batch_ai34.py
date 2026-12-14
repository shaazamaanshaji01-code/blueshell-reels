# family: written by a free AI (openrouter / meta/muse-ember-1.1:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd152', 'kids_small', 'B', 'home', 'കുട്ടികൾക്ക് ബോട്ടിൽ ഭക്ഷണം മിതമാകുമോ?', [('A', 'wide', 'അരുണേ, കുട്ടികൾക്ക് ബോട്ടിലെ ഭക്ഷണം എരിവ് കൂടുതൽ ആകുമോ എന്ന് പേടിയുണ്ട്'), ('V', 'V', 'സ്നേഹേ, കുട്ടികൾക്ക് മിതമായ ഭക്ഷണം വേണമെന്ന് മുൻകൂട്ടി പറയാമോ?'), ('A', 'A', 'മെനുവും എരിവും ഓരോ ബോട്ടിലും ദിവസവും മാറും അതുകൊണ്ട് വാട്സാപ്പിൽ ചോദിച്ച് വാങ്ങണം'), ('V', 'wide', 'എരിവ് കുറച്ച് വേണമെന്ന്\nമുൻകൂട്ടി പറയൂ')],
 'കുട്ടികളുടെ ഭക്ഷണം\nചോദിച്ചു പറയൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി ആലപ്പുഴയിലെ ബോട്ട് ഹൗസ് യാത്രയ്ക്ക് ഭക്ഷണത്തെക്കുറിച്ച് പലരും ചോദിക്കാറുണ്ട്. എരിവ് കുറഞ്ഞ മിതമായ ഭക്ഷണം കുട്ടികൾക്ക് വേണമെന്ന് മുൻകൂട്ടി പറയാമോ എന്ന് ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പാക്കുക. നിങ്ങളുടെ കുട്ടികൾക്ക് എരിവ് പറ്റുമോ?',
 cap_en='Many parents ask whether food on an Alleppey boat house trip will be too spicy for kids. Ask in advance if mild food for children is possible and get the reply on WhatsApp. Can your kids handle spicy food?',
 cap_mg='Kuttikalumayi Alleppey-ile boat house yathraykku bhakshane kurichu palarum chodikkunnu. Erivu kuranja mitha bhakshanam kuttikalkku venam ennu munkootti parayamo ennu chodichu WhatsApp-il urappakkuka. Ningalude kuttikalkku erivu pattumo?')
