import os
import logging
from typing import List
from git import Repo, GitCommandError

logger = logging.getLogger(__name__)

class GitScanner:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        try:
            self.repo = Repo(repo_path, search_parent_directories=True)
            self.is_valid = True
        except Exception as e:
            logger.error(f"Not a valid git repository or GitPython failed: {e}")
            self.is_valid = False

    def get_modified_files(self) -> List[str]:
        if not self.is_valid:
            logger.warning("Cannot get modified files: not a git repo")
            return []
            
        modified_files = []
        try:
            # Get modified files (not yet staged)
            for item in self.repo.index.diff(None):
                if item.a_path.endswith('.py'):
                    modified_files.append(os.path.join(self.repo.working_dir, item.a_path))
                    
            # Get staged files
            for item in self.repo.index.diff('HEAD'):
                if item.a_path.endswith('.py'):
                    modified_files.append(os.path.join(self.repo.working_dir, item.a_path))
                    
            # Get untracked files
            for path in self.repo.untracked_files:
                if path.endswith('.py'):
                    modified_files.append(os.path.join(self.repo.working_dir, path))
                    
        except GitCommandError as e:
            logger.error(f"Git command failed: {e}")
            
        # Deduplicate
        return list(set(modified_files))
