import unittest, os, importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('plugin',Path(__file__).parents[1]/'__init__.py')
plugin=importlib.util.module_from_spec(spec); spec.loader.exec_module(plugin)
class ProfileTests(unittest.TestCase):
 def test_default(self):
  old=os.environ.pop('HERMES_HOME',None)
  try: self.assertEqual(plugin.profile_name(),'default')
  finally:
   if old is not None: os.environ['HERMES_HOME']=old
 def test_scoped(self):
  old=os.environ.get('HERMES_HOME'); os.environ['HERMES_HOME']='/tmp/profiles/example'
  try: self.assertEqual(plugin.profile_name(),'example')
  finally:
   if old is None: os.environ.pop('HERMES_HOME',None)
   else: os.environ['HERMES_HOME']=old
if __name__=='__main__': unittest.main()
