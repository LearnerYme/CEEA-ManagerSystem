import os
import sys
import random
from conf import Args
from yLog import yLog

l = yLog('.Manager.log')

if len(sys.argv) != 2:
    raise Exception('Usage: python3 manager.py submit')

mode = sys.argv[1]
assert(mode == 'submit')

l.log(f'[LOG] - Manager System: Submit mode')
fileList = Args.fileList
maxFilesPerJob = Args.maxFilesPerJob
with open(fileList, 'r') as f:
    files = f.readlines()
files = [item.strip() for item in files]
nFiles = len(files)
l.log(f'[LOG] - Manager System: File list read, number of files: {nFiles}')
nJobs = (nFiles + maxFilesPerJob - 1) // maxFilesPerJob
subFileLists = []

for jobId in range(nJobs):
    st = jobId * maxFilesPerJob
    ed = min((jobId + 1) * maxFilesPerJob, nFiles)
    nFilesInJob = ed - st
    indices = list(range(st, ed))
    jobFiles = [files[i] for i in indices]
    subFileLists.append(jobFiles)

targetPath = Args.targetPath
l.log(f'[LOG] - Manager System: Target path: {targetPath}')
assert(os.path.exists(targetPath))

sandBox = Args.sandBox
sandBoxName = Args.sandBoxName
l.log(f'[LOG] - Manager System: Creating {sandBoxName}, items:')
for item in sandBox:
    l.log(f'\t{item}')
os.system(f'tar -zcvf {sandBoxName} {" ".join(sandBox)}')

os.mkdir(f'{targetPath}/items')
os.system(f'cp {os.getcwd()}/{sandBoxName} {targetPath}/items/sandBox.tgz')
jobFile = Args.jobFile
for idx in range(nJobs):
    # prepare the folder
    os.mkdir(f'{targetPath}/job{idx}')
    # then copy the slurm job file
    os.system(f'cp {os.getcwd()}/{jobFile} {targetPath}/job{idx}/{jobFile}')
    os.system(f'sed -i "s|__JOBID__|{idx}|g" {targetPath}/job{idx}/{jobFile}')
    os.system(f'chmod +x {targetPath}/job{idx}/{jobFile}')
    # prepare file list
    with open(f'{targetPath}/items/job{idx}.list', 'w') as f:
        f.write('\n'.join(subFileLists[idx]))

    os.system(f'cd {targetPath}/job{idx} && sbatch {jobFile}')
    l.log(f'[LOG] - Manager System:Job {idx} submitted')

l.log('[LOG] - Manager System: All jobs submitted.')