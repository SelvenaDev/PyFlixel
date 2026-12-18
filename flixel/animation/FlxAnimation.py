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

  @property
  def frameRate(self):
    return self._frameRate

  @frameRate.setter
  def frameRate(self, value):
    self._frameRate = value
    
  @property
  def curFrame(self):
    return self._curFrame
    
  @curFrame.setter
  def curFrame(self, value):
    self._curFrame = value
  
  @property
  def numFrames(self):
    return len(self.frames)
  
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
  
  def pause():
    self.paused = True
  
  def resume():
    self.paused = False
  
  def reversed():
    self._reversed = not self._reversed
  
  def update(elapsed: flaot):
    curFrameDuration = getCurrentFrameDuratio()
    if (curFrameDuration == 0 or finished or paused):
      return
    self._frameTimer += elapsed * timeScale
    while (self._frameTimer > curFrameDuration and not finished):
      self._frameTimer -= curFrameDuration
      if (reversed):
        if (looped and curFrame == loopPoint):
          self._curFrame = self._numFrame - 1
