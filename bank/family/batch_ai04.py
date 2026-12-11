# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd019', 'joint_family', 'B', 'sunset', 'വലിയ കുടുംബം ഒരേ ബോട്ടിലേ? സൂക്ഷിക്കൂ', [('A', 'wide', 'ലിജോ, പ്രായങ്ങളെല്ലാം വ്യത്യസ്തമാണ്, ശ്രദ്ധ വേണം.'), ('V', 'V', 'രശ്മീ, കുട്ടികൾക്ക് അവരുടെ സ്ഥലം വേണം.'), ('A', 'A', 'വയസ്സുള്ളവർക്ക് എളുപ്പമുള്ള കയറ്റം വേണം.'), ('V', 'wide', 'ഓരോരുത്തർക്കും ആവശ്യമായ സഹായം നൽകണം.')],
 'ഓരോരുത്തർക്കും\nയോജിക്കുന്ന സഹായം', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഒരുമിച്ചുള്ള കുടുംബ യാത്രയിൽ എല്ലാവരുടെയും പ്രായവും ആവശ്യങ്ങളും വ്യത്യസ്തമാണ്. കുട്ടികൾക്ക് സുരക്ഷിത സ്ഥലങ്ങൾ, വയസ്സുള്ളവർക്ക് എളുപ്പമുള്ള കയറ്റം എന്നിവ ഉറപ്പുവരുത്തണം. എല്ലാവർക്കും കൂടി സുഖപ്രദമായ യാത്ര ലഭിക്കട്ടെ.',
 cap_en='Joint family trips require attention to varying ages and needs. Ensure safe spaces for children and easy boarding for elders. Aim for a comfortable journey for everyone.',
 cap_mg='Oryumichulla kudumb yaathrayil ellavarunna prayayum aavashyangalum vythyastam. Kuttilikkul surakshitha sthalaangal, vayassullavarkku eluppamulla kairattam enna urappuvarkkethum. Ellavarukkum koodi sukhapradama yaathra labikkatte.')
