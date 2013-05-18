
import fcntl, struct, sys

from mtioctl import *

# struct mtop
#   {
#     short int mt_op;		/* Operations defined below.  */
#     int mt_count;		/* How many of them.  */
#   };
def struct_mtop(op, count):
    return struct.pack ('hi', op, count)


#        struct mtget {
#            long   mt_type;
#            long   mt_resid;
#            /* the following registers are device dependent */
#            long   mt_dsreg;
#            long   mt_gstat;
#            long   mt_erreg;
#            /* The next two fields are not always used */
#            daddr_t          mt_fileno;
#            daddr_t          mt_blkno;
#        };

def mtiocget(fd):
    buf = fcntl.ioctl (fd, MTIOCGET, struct.pack("7l", 0,0,0,0,0,0,0))
    return struct.unpack("7l", buf)[3]


def offline(fd):
    fcntl.ioctl (fd, MTIOCTOP, struct_mtop (MTOFFL, 1))


def weof(fd, count=1):
    fcntl.ioctl (fd, MTIOCTOP, struct_mtop (MTWEOF, count))

def load(fd):
    fcntl.ioctl (fd, MTIOCTOP, struct_mtop (MTLOAD, 1))
    fcntl.ioctl (fd, MTIOCTOP, struct_mtop (MTEOM, 1))

def unload(fd):
    fcntl.ioctl (fd, MTIOCTOP, struct_mtop (MTUNLOAD, 1))

