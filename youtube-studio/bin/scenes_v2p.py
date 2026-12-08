# Video 2, photo edition: same narration and scenes as scenes_v2, plus a photo per section.
import os, importlib.util
_s = importlib.util.spec_from_file_location("v2", os.path.join(os.path.dirname(__file__), "scenes_v2.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCENES, NEEDS_B = _m.SCENES, _m.NEEDS_B
# Photos: existing ones (A, NIGHT, TABLE, HANDS, MORNING) + to generate (Q1 landlord letter, Q3 cash split,
# Q8 mechanic, Q10 waitress tips). Thumbnail photo: T2.
PH = {0: "Q1", 1: "TABLE", 3: "A", 5: "Q1", 9: "MORNING", 10: "A", 11: "Q3", 15: "Q3", 16: "MORNING", 17: "MORNING",
      20: "NIGHT", 21: "NIGHT", 22: "TABLE", 23: "HANDS", 25: "MORNING", 27: "TABLE", 28: "HANDS", 31: "Q8", 33: "MORNING",
      34: "Q1", 35: "HANDS", 39: "HANDS", 40: "TABLE", 41: "HANDS", 44: "MORNING", 45: "Q1", 46: "HANDS", 47: "A", 48: "TABLE"}
