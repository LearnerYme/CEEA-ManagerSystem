#!/bin/bash
#SBATCH --job-name=Ana__JOBID__
#SBATCH --cpus-per-task=1
#SBATCH --ntasks=1
#SBATCH --error=.job.err
#SBATCH --output=.job.out
#SBATCH --partition=debug

echo "
#########################################################################
#  Manager System on CEE Farm                                           #
#  Generation: 1                                                        #
#  Series: Vallina                                                      #
#  Author: Yige Huang <huangyige@impcas.ac.cn>                          #
#     What we observe is not nature itself,                             #
#                 but nature exposed to our method of questioning.      #
#                                                       -- Heisenberg   #
#########################################################################
"

# rave - use Xionghong's
export LD_LIBRARY_PATH="$LD_LIBRARY_PATH:/public/home/hexh/simulation/local/install/rave/lib/"

# unpack sand box
echo "[LOG] - JOB: Unpacking sand box"
cp ../items/sandBox.tgz ./sandBox.tgz
tar -zxvf sandBox.tgz

# copy file list
echo "[LOG] - JOB: Preparing file list"
cp ../items/job__JOBID__.list ./file.list

# put your command lines here
if [ ! -f run ]; then
    echo "[LOG] - JOB: Executable not found"
    exit 701
fi
if [ ! -f file.list ]; then
    echo "[LOG] - JOB: File list not found"
    exit 702
fi
./run file.list __JOBID__

# end of jobs
echo "[LOG] - JOB: __JOBID__ done!"
