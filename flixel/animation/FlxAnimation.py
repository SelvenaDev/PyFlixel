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

  def stop(self)
  
