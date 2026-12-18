from flixel import FlxG

class FlxAnimation(FlxBaseAnimation):
  def __init__(self):
    self._frameRate = 0.0
    self._curFrame = 0
    self.frames = []
    self._finished = True
    self.paused = True
    self.looped = True
    self.loopPoint = 0
    self._reversed = False
    self.flipX = False
    self.flipY = False
    self.timeScale = 1.0
    self._frameTimer = 0
    self_.numFrames = 0
    super().__init__(parent, name)

  @property
  def frameRate(self):
    return self.frameRate

  @frameRate.setter
  def frameRate(self, value: float):
    self._frameRate = value
    self.frame_duration = (1.0 / value if value > 0 else 0)
    return value;
    
  @property
  def curFrame(self):
    return self._curFrame
    
  @curFrame.setter
  def curFrame(self, value):
    maxFrameIndex = self._numFrames - 1
    temp_frame = (maxFrameIndex - frame) if reversed else frame
    
  
  @property
  def numFrames(self):
    return self
  
  @property
  def finished(self):
    return self._finished

  def destroy(self) :
    self.frames = None
    self.name = None
    super().destroy()
  
  def play(self, Force: bool = False, Reversed: bool = False, Frame: int = 0) -> None:
    if (not Force and not finished and reversed == Reversed):
      self.paused = False
      return
    self.reversed = Reversed
    self.paused = False
    self._frameTimer = 0
    self.finished = frameDuration == 0
    maxFrameIndex: int = self.numFrames - 1
    if (Frame < 0):
      self.curFrame = FlxG.random.int(0, maxFrameIndex)
    else:
      if (Frame > self.maxFrameIndex):
        Frame = maxFrameIndex
      if (self.reversed):
        Frame = (maxFrameIndex - Frame)
      self.curFrame = Frame
    if (self.finished):
      self.parent.fireFinishCallback(name)

  def restart(self):
    play(self, True, reversed)

  def stop(self):
    self._finished = True
    self.paused = True
  
  def reset(self):
    stop(self)
    self._curFrame = (self._numFrames - 1) if self._reversed else 0

  def finish(self):
    stop()
    self._curFrame = 0 if self._reversed else (self._numFrames - 1)
  
  def pause(self):
    self.paused = True
  
  def resume(self):
    self.paused = False
  
  def reversed(self):
    self._reversed = not self._reversed
  
  def update(self, elapsed: flaot):
    curFrameDuration = getCurrentFrameDuration()
    if (curFrameDuration == 0 or finished or paused):
      return
    self._frameTimer += elapsed * timeScale
    while (self._frameTimer > curFrameDuration and not finished):
      self._frameTimer -= curFrameDuration
      if (reversed):
        if (looped and curFrame == loopPoint):
          self._curFrame = self._numFrame - 1
          parent.fireLoopCallback(name)
        else:
          self._curFrame -= 1
      else:
        if (self.looped and self._curFrame == self._numFrames - 1):
          self._curFrame = self.loopPoint
          parent.fireLoopCallback(name)
        else:
          self._curFrame += 1
      if (finished):
        break
      curFrameDuration = getCurrentFrameDuration()
  def getCurrentFrameDuration(self):
    cur_frame_duration = self.parent.get_frame_duration(
    self.frames[self.cur_frame]
    )
    return cur_frame_duration if cur_frame_duration > 0 else self.frame_duration
  def clone(self, newParent: FlxAnimationController) -> FlxAnimationController:
    return FlxAnimation(newParent, self.name, self.frames, self.frameRate, self.looped, self.flipX, self.flipY)
