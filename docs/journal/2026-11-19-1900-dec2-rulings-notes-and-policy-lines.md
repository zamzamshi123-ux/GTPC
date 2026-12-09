# 2026-11-19: dec2, the maintainer's rulings on #3296: three tags become notes, three policy lines

**Done:** comments and CONTRIBUTING.md only; no bytes change.
- **#2827**, GetMovieMedia (4e7990, AudioFileQT.cpp): the `goto bail` tag is a plain note. Every error leaving
  through one `bail:` return is the error idiom of Apple's QuickTime sample code, so it's most likely the original's
  (maintainer).
- **#775**, CGenericGameStorage::GetCurrentVersionNumber (5d0f50, GenericGameStorage_overlap.cpp): the tag is a plain
  note. The original used `__DATE__`/`__TIME__`, and the literals are the original build's values. The maintainer wants
  no redefinition and no other system for them.
- **#3437**, CAutomobile::PreRender (6aab50, Automobile.cpp): the lone `else` is untagged. Its line of its own is
  layout only, and layout isn't tagged. #3437 stays open for its other site, CEntity::DoesNotCollideWithFlyers's
  ternary (Entity.cpp), which isn't layout.
- CONTRIBUTING.md gets three policy lines next to #3468's:
  - inline bodies live in their class's own .h or .cpp (#3045);
  - line layout isn't tagged (#3437);
  - live code that does a pad's job is preferred to a dead pad, as long as it adds no noise (#2726).
