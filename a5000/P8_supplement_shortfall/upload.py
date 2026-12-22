"""Use the established P6 immutable rclone protocol with P8 records and root."""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'P6_scaling_cohort'))
import common,deliver
common.HERE=HERE
deliver.HERE=HERE
if __name__=='__main__':deliver.main()
