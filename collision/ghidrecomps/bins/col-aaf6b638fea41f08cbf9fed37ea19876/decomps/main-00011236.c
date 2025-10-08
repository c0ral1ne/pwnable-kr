
/* WARNING: Function: __x86.get_pc_thunk.bx replaced with injection: get_pc_thunk_bx */

undefined4 main(int param_1,undefined4 *param_2)

{
  size_t sVar1;
  int iVar2;
  __gid_t __egid;
  __gid_t __rgid;
  
  if (param_1 < 2) {
    printf("usage : %s [passcode]\n",*param_2);
  }
  else {
    sVar1 = strlen((char *)param_2[1]);
    if (sVar1 == 0x14) {
      iVar2 = check_password(param_2[1]);
      if (iVar2 == hashcode) {
        __egid = getegid();
        __rgid = getegid();
        setregid(__rgid,__egid);
        system("/bin/cat flag");
      }
      else {
        puts("wrong passcode.");
      }
    }
    else {
      puts("passcode length should be 20 bytes");
    }
  }
  return 0;
}

