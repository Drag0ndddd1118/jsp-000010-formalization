import FtpEvalBench.NABC_abc
import JSP0010

namespace Submission

/-- Official MathDB `#316096` (`NABC_abc`) silent submission entrypoint. -/
theorem solution : Problem.Target := by
  intro ε hε
  exact JSP0010.abc ε hε

end Submission
