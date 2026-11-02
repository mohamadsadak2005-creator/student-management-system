"""Business services (repository + domain rules) for the application.

Modules
-------
``students``   registration, edition, search and academic numbers (US01, US02, US06)
``courses``    course catalogue (US05)
``grades``     mark capture, weighting and transcript (US03, US04)
``analytics``  dashboard indicators (US07)
``validation`` shared validation helpers
"""

__all__ = ["analytics", "courses", "grades", "students", "validation"]
